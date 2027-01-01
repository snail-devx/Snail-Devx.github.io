#!/usr/bin/env python3
"""将上游 skills/<name>/ 打包为带时间戳的 zip，放入 Pages 仓库 skills/<name>/ 目录，
并幂等更新 skills/index.md 的下载区块。

用法：
    python scripts/prepare-skills.py <上游 skills 目录> <Pages skills 目录>
"""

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


def main():
    if len(sys.argv) != 3:
        print("用法: python prepare-skills.py <上游 skills 目录> <Pages skills 目录>")
        sys.exit(2)
    src_root, dst_root = sys.argv[1], sys.argv[2]
    if not os.path.isdir(src_root):
        print("上游目录不存在: {}".format(src_root))
        sys.exit(1)
    os.makedirs(dst_root, exist_ok=True)
    index_path = os.path.join(dst_root, "index.md")
    manifest_path = os.path.join(dst_root, MANIFEST)

    manifest = {}
    if os.path.isfile(manifest_path):
        try:
            with open(manifest_path, encoding="utf-8") as f:
                manifest = json.load(f)
        except (ValueError, OSError):
            manifest = {}

    now = datetime.now(timezone(timedelta(hours=8)))
    stamp = now.strftime("%Y%m%d-%H%M%S")
    today = now.strftime("%Y-%m-%d")
    entries = []

    for name in sorted(os.listdir(src_root)):
        skill_dir = os.path.join(src_root, name)
        skill_md = os.path.join(skill_dir, "SKILL.md")
        if not os.path.isdir(skill_dir) or not os.path.isfile(skill_md):
            continue

        digest = content_hash(skill_dir)
        skill_dst = os.path.join(dst_root, name)
        record = manifest.get(name, {})
        zip_name = record.get("zip", "")
        zip_path = os.path.join(skill_dst, zip_name) if zip_name else ""
        reused = (
            record.get("hash") == digest
            and zip_name
            and os.path.isfile(zip_path)
        )

        if reused:
            pack_date = record.get("date", today)
        else:
            os.makedirs(skill_dst, exist_ok=True)
            zip_name = "{}-{}.zip".format(name, stamp)
            zip_path = os.path.join(skill_dst, zip_name)
            if os.path.exists(zip_path):
                zip_name = "{}-{}-{}.zip".format(name, stamp, now.strftime("%f")[:3])
                zip_path = os.path.join(skill_dst, zip_name)
            zip_skill(skill_dir, zip_path, name)
            manifest[name] = {"zip": zip_name, "hash": digest, "date": today}
            pack_date = today

        fm = parse_front_matter(open(skill_md, encoding="utf-8").read())
        display = fm_scalar(fm, "display-name") or fm_scalar(fm, "name") or name
        size_kb = os.path.getsize(zip_path) / 1024
        entries.append((display, name, zip_name, size_kb, pack_date))
        print("{}: {}/{} ({})".format("复用" if reused else "打包", name, zip_name, digest[:8]))

    # 迁移：清理旧版平铺在 skills/ 根目录下的 <name>.zip
    for filename in os.listdir(dst_root):
        path = os.path.join(dst_root, filename)
        if filename.endswith(".zip") and os.path.isfile(path):
            os.remove(path)
    # 清理上游已移除技能的清单条目（历史 zip 保留）
    valid = {e[1] for e in entries}
    for key in list(manifest.keys()):
        if key not in valid:
            del manifest[key]

    with open(manifest_path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2, sort_keys=True)
        f.write("\n")

    lines = ["## 可下载技能", ""]
    if entries:
        for display, name, zip_name, size_kb, pack_date in entries:
            lines.append(
                "- **{}**：[{}]({}/{})（{:.1f} KB，{}，含 `SKILL.md`、`references/`、`assets/`）".format(
                    display, zip_name, name, zip_name, size_kb, pack_date
                )
            )
    else:
        lines.append("暂无可下载技能。")
    lines.append("")
    lines.append("> 压缩包按技能名分目录存放并保留历史版本，下载链接始终指向最新打包结果（由 Snail.NET 仓库自动更新）。")
    block = "\n".join(lines)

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
