#!/usr/bin/env python3
"""将上游 skills/<name>/ 打包为 <技能名>_yyyyMMdd_HHmmss.zip，放入 Pages 仓库 skills/<name>/ 目录，
并幂等更新 skills/index.md 的下载区块（按来源仓库分章节，附提交消息作为更新说明）。

用法：
    python scripts/prepare-skills.py <上游 skills 目录> <Pages skills 目录> \
        [--source-repo owner/repo] [--sync-info path]

--sync-info 为 collect-skill-commits.py 生成的 JSON，包含 source_repo、head_commit 与各技能提交消息。
"""

import argparse
import hashlib
import json
import os
import re
import sys
import zipfile
from datetime import datetime, timedelta, timezone

# 排除编译中间产物与系统文件，避免把 obj/bin 等打进技能包
EXCLUDE_DIRS = {"obj", "bin", ".git", "__pycache__", ".vs", "node_modules"}
EXCLUDE_FILES = {".DS_Store", "Thumbs.db"}
START = "<!-- skills-downloads:start -->"
END = "<!-- skills-downloads:end -->"
MANIFEST = ".skills-manifest.json"
FIXED_TIME = (1980, 1, 1, 0, 0, 0)  # 固定 zip 条目时间戳，保证相同内容产出相同文件
DEFAULT_SOURCE = "snail-devx/Snail.NET"
HISTORY_LIMIT = 10
LEGACY_ZIP_RE = re.compile(r"^(?P<name>.+)[_-](?P<date>\d{8})[_-]?(?P<time>\d{6})(?:-\d{3})?\.zip$")
ZIP_NAME_RE = re.compile(r"^.+_\d{8}_\d{6}\.zip$")


def iter_files(skill_dir):
    for root, dirs, files in os.walk(skill_dir):
        dirs[:] = sorted(d for d in dirs if d not in EXCLUDE_DIRS)
        for name in sorted(files):
            if name in EXCLUDE_FILES:
                continue
            full = os.path.join(root, name)
            rel = os.path.relpath(full, skill_dir).replace(os.sep, "/")
            yield full, rel


def content_hash(skill_dir):
    """按相对路径与文件内容计算确定性哈希，用于判断技能是否真的更新过。"""
    h = hashlib.sha256()
    for full, rel in iter_files(skill_dir):
        h.update(rel.encode("utf-8"))
        h.update(b"\0")
        with open(full, "rb") as f:
            for chunk in iter(lambda: f.read(65536), b""):
                h.update(chunk)
        h.update(b"\0")
    return h.hexdigest()


def zip_skill(skill_dir, zip_path, arc_root):
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for full, rel in iter_files(skill_dir):
            info = zipfile.ZipInfo(arc_root + "/" + rel, date_time=FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = (os.stat(full).st_mode & 0xFFFF) << 16
            with open(full, "rb") as f:
                zf.writestr(info, f.read())


def parse_front_matter(text):
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    return m.group(1) if m else ""


def fm_scalar(fm, key):
    """读取 YAML 简单标量或折叠多行（> / >-）字段，支持 metadata 等嵌套块。"""
    m = re.search(r"^[ \t]*{}:\s*(>+|-)?\s*(.*)$".format(re.escape(key)), fm, re.M)
    if not m:
        return ""
    folded = bool(m.group(1))
    value = m.group(2).strip()
    if not folded:
        return value.strip("\"'")
    base_indent = len(m.group(0)) - len(m.group(0).lstrip(" \t"))
    parts = [value] if value else []
    for line in fm[m.end():].splitlines():
        if not line.strip():
            continue
        indent = len(line) - len(line.lstrip(" \t"))
        if indent > base_indent:
            parts.append(line.strip())
        else:
            break
    return " ".join(p for p in parts if p).strip("\"'")


def load_manifest(path, default_source):
    """读取清单，兼容旧版平铺结构（顶层键为技能名），迁移到按来源仓库分组的 v2 结构。"""
    raw = {}
    if os.path.isfile(path):
        try:
            with open(path, encoding="utf-8") as f:
                raw = json.load(f)
        except (ValueError, OSError):
            raw = {}
    if not isinstance(raw, dict):
        raw = {}
    if "sources" in raw and isinstance(raw["sources"], dict):
        return raw
    migrated = {"version": 2, "sources": {default_source: {"last_source_commit": None, "skills": {}}}}
    for name, rec in raw.items():
        if isinstance(rec, dict) and rec.get("zip"):
            migrated["sources"][default_source]["skills"][name] = {
                "zip": rec.get("zip", ""),
                "hash": rec.get("hash", ""),
                "date": rec.get("date", ""),
                "display": name,
                "notes": [],
                "history": [],
            }
    return migrated


def migrate_legacy_zips(manifest, dst_root):
    """把旧格式压缩包迁移为 <技能名>_yyyyMMdd_HHmmss.zip，保留历史包链接。"""
    changed = False

    def fix_entry(entry, name):
        nonlocal changed
        old_zip = entry.get("zip", "")
        if not old_zip or ZIP_NAME_RE.match(old_zip):
            return
        m = LEGACY_ZIP_RE.match(old_zip)
        if not m:
            return
        new_zip = "{}_{}_{}.zip".format(name, m.group("date"), m.group("time"))
        old_path = os.path.join(dst_root, name, old_zip)
        new_path = os.path.join(dst_root, name, new_zip)
        if os.path.isfile(old_path) and not os.path.exists(new_path):
            os.rename(old_path, new_path)
        entry["zip"] = new_zip
        changed = True

    for src in manifest.get("sources", {}).values():
        for name, rec in src.get("skills", {}).items():
            fix_entry(rec, name)
            for h in rec.get("history", []) or []:
                if isinstance(h, dict):
                    fix_entry(h, name)
    return changed


def next_zip_name(name, skill_dst, now):
    """生成 <技能名>_yyyyMMdd_HHmmss.zip；同秒冲突时顺延秒数，始终严格保持格式。"""
    for offset in range(60):
        ts = (now + timedelta(seconds=offset)).strftime("%Y%m%d_%H%M%S")
        candidate = "{}_{}.zip".format(name, ts)
        if not os.path.exists(os.path.join(skill_dst, candidate)):
            return candidate
    raise RuntimeError("无法为技能 {} 生成唯一的压缩包名称".format(name))


def zip_pack_date(zip_name):
    m = re.search(r"_(\d{4})(\d{2})(\d{2})_\d{6}\.zip$", zip_name)
    return "{}-{}-{}".format(m.group(1), m.group(2), m.group(3)) if m else ""


def normalize_notes(value):
    if isinstance(value, str):
        return [value.strip()] if value.strip() else []
    if isinstance(value, list):
        return [str(x).strip() for x in value if str(x).strip()]
    return []


def md_text(text):
    """转义提交消息中的 Markdown 特殊字符，避免破坏列表结构。"""
    return re.sub(r"([*_\[\]<>|`])", r"\\\1", str(text).strip())


def format_commit(line):
    parts = str(line).strip().split(" ", 1)
    if len(parts) == 2 and re.fullmatch(r"[0-9a-fA-F]{4,40}", parts[0]):
        return "`{}` {}".format(parts[0], md_text(parts[1]))
    return md_text(line)


def render_block(manifest):
    lines = ["## 来源仓库", ""]
    sources = manifest.get("sources", {})
    if not sources:
        lines.append("暂无可下载技能。")
        lines.append("")
        return "\n".join(lines)

    for source_repo in sorted(sources):
        repo_name = source_repo.split("/")[-1] or source_repo
        lines.append("### [{}](https://github.com/{})".format(repo_name, source_repo))
        lines.append("")
        skills = sources[source_repo].get("skills", {})
        if not skills:
            lines.append("暂无可下载技能。")
            lines.append("")
            continue
        for name in sorted(skills):
            rec = skills[name]
            zip_name = rec.get("zip", "")
            if not zip_name:
                continue
            display = rec.get("display") or name
            zip_rel = "{}/{}".format(name, zip_name)
            meta = []
            size_kb = rec.get("size_kb")
            if size_kb is not None:
                meta.append("{:.1f} KB".format(size_kb))
            if rec.get("date"):
                meta.append(rec["date"])
            meta_text = "（{}）".format("，".join(meta)) if meta else ""
            lines.append("- **{}**：[{}]({}){}".format(md_text(display), zip_name, zip_rel, meta_text))
            notes = normalize_notes(rec.get("notes"))
            if notes:
                lines.append("  - 更新说明：")
                for note in notes:
                    lines.append("    - {}".format(format_commit(note)))
            history = rec.get("history", [])
            if isinstance(history, list) and history:
                lines.append("  - 历史版本：")
                for h in history[-HISTORY_LIMIT:][::-1]:
                    h_zip = h.get("zip", "")
                    if not h_zip:
                        continue
                    h_notes = normalize_notes(h.get("notes"))
                    h_meta = []
                    if h.get("date"):
                        h_meta.append(h["date"])
                    if h_notes:
                        h_meta.append("更新说明：{}".format(" / ".join(format_commit(n) for n in h_notes)))
                    h_meta_text = "（{}）".format("；".join(h_meta)) if h_meta else ""
                    lines.append("    - [{}]({}/{}){}".format(h_zip, name, h_zip, h_meta_text))
        lines.append("")

    lines.append("> 压缩包按来源仓库分章节、按技能名分目录存放并保留历史版本；下载链接始终指向最新包，「更新说明」取自来源仓库对应技能的提交消息。")
    lines.append("")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="打包技能并更新 Pages 技能文档")
    parser.add_argument("src_root", help="上游 skills 目录")
    parser.add_argument("dst_root", help="Pages skills 目录")
    parser.add_argument("--source-repo", default=DEFAULT_SOURCE, help="来源仓库 owner/repo")
    parser.add_argument("--sync-info", help="collect-skill-commits.py 生成的 JSON 路径")
    args = parser.parse_args()

    src_root, dst_root = args.src_root, args.dst_root
    if not os.path.isdir(src_root):
        print("上游目录不存在: {}".format(src_root))
        sys.exit(1)
    os.makedirs(dst_root, exist_ok=True)
    index_path = os.path.join(dst_root, "index.md")
    manifest_path = os.path.join(dst_root, MANIFEST)

    sync_info = {}
    if args.sync_info:
        with open(args.sync_info, encoding="utf-8") as f:
            sync_info = json.load(f)
    source_repo = sync_info.get("source_repo") or args.source_repo or DEFAULT_SOURCE
    head_commit = sync_info.get("head_commit") or ""
    notes_by_skill = sync_info.get("skills", {}) if isinstance(sync_info.get("skills"), dict) else {}

    manifest = load_manifest(manifest_path, source_repo)
    if migrate_legacy_zips(manifest, dst_root):
        print("已将旧格式压缩包迁移为 <技能名>_yyyyMMdd_HHmmss.zip")
    sources = manifest.setdefault("sources", {})
    src_state = sources.setdefault(source_repo, {"last_source_commit": None, "skills": {}})
    src_state.setdefault("skills", {})
    if head_commit:
        src_state["last_source_commit"] = head_commit

    now = datetime.now(timezone(timedelta(hours=8)))

    for name in sorted(os.listdir(src_root)):
        skill_dir = os.path.join(src_root, name)
        skill_md = os.path.join(skill_dir, "SKILL.md")
        if not os.path.isdir(skill_dir) or not os.path.isfile(skill_md):
            continue

        digest = content_hash(skill_dir)
        skill_dst = os.path.join(dst_root, name)
        record = src_state["skills"].get(name, {})
        zip_name = record.get("zip", "")
        zip_path = os.path.join(skill_dst, zip_name) if zip_name else ""
        reused = (
            record.get("hash") == digest
            and zip_name
            and os.path.isfile(zip_path)
        )
        notes = normalize_notes(notes_by_skill.get(name, []))
        fm = parse_front_matter(open(skill_md, encoding="utf-8").read())
        display = fm_scalar(fm, "display-name") or fm_scalar(fm, "name") or name

        if reused:
            if not record.get("notes") and notes:
                record["notes"] = notes
            print("复用: {}/{}".format(name, zip_name))
        else:
            os.makedirs(skill_dst, exist_ok=True)
            new_zip = next_zip_name(name, skill_dst, now)
            new_path = os.path.join(skill_dst, new_zip)
            zip_skill(skill_dir, new_path, name)
            history = list(record.get("history", []))
            if zip_name and record.get("hash"):
                history.append({
                    "zip": zip_name,
                    "date": record.get("date", ""),
                    "notes": normalize_notes(record.get("notes")),
                })
            record = {
                "zip": new_zip,
                "hash": digest,
                "date": zip_pack_date(new_zip),
                "display": display,
                "notes": notes,
                "history": history,
                "size_kb": round(os.path.getsize(new_path) / 1024, 1),
            }
            print("打包: {}/{} ({})".format(name, new_zip, digest[:8]))

        record["display"] = display
        if record.get("size_kb") is None:
            record["size_kb"] = round(os.path.getsize(zip_path) / 1024, 1)
        src_state["skills"][name] = record

    # 迁移：清理旧版平铺在 skills/ 根目录下的 <name>.zip
    for filename in os.listdir(dst_root):
        path = os.path.join(dst_root, filename)
        if filename.endswith(".zip") and os.path.isfile(path):
            os.remove(path)
    # 清理上游已移除技能的清单条目（历史 zip 保留）
    valid = set()
    for entry in os.listdir(src_root):
        if os.path.isfile(os.path.join(src_root, entry, "SKILL.md")):
            valid.add(entry)
    for key in list(src_state["skills"].keys()):
        if key not in valid:
            del src_state["skills"][key]

    # 校验所有当前与历史压缩包名均符合 <技能名>_yyyyMMdd_HHmmss.zip
    for src in manifest.get("sources", {}).values():
        for rec in src.get("skills", {}).values():
            for entry in [rec] + list(rec.get("history", []) or []):
                z = entry.get("zip", "")
                if z and not ZIP_NAME_RE.match(z):
                    raise RuntimeError("压缩包命名不符合规则: {}".format(z))

    with open(manifest_path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2, sort_keys=True)
        f.write("\n")

    block = render_block(manifest)
    old = open(index_path, encoding="utf-8").read() if os.path.isfile(index_path) else ""
    if START in old and END in old:
        before, rest = old.split(START, 1)
        _, after = rest.split(END, 1)
        prefix = before.rstrip() + "\n\n" if before.rstrip() else ""
        tail = after.lstrip("\n")
        new = prefix + START + "\n" + block + "\n" + END + "\n" + tail
    else:
        prefix = old.rstrip() + "\n\n" if old.rstrip() else ""
        new = prefix + START + "\n" + block + "\n" + END + "\n"
    with open(index_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(new)
    print("已更新: {}".format(index_path))


if __name__ == "__main__":
    main()
