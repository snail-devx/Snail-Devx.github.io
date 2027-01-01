#!/usr/bin/env python3
"""将上游 skills/<name>/ 打包为 zip 放入 Pages 仓库 skills/ 目录，并幂等更新 skills/index.md 的下载区块。

用法：
    python scripts/prepare-skills.py <上游 skills 目录> <Pages skills 目录>
"""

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


def zip_skill(skill_dir, zip_path, arc_root):
    # 固定条目时间戳，保证相同内容产出完全一致的 zip（避免无意义的自动提交）
    fixed_time = (1980, 1, 1, 0, 0, 0)
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for root, dirs, files in os.walk(skill_dir):
            dirs[:] = sorted(d for d in dirs if d not in EXCLUDE_DIRS)
            for name in sorted(files):
                if name in EXCLUDE_FILES:
                    continue
                full = os.path.join(root, name)
                rel = os.path.relpath(full, skill_dir).replace(os.sep, "/")
                info = zipfile.ZipInfo(arc_root + "/" + rel, date_time=fixed_time)
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = (os.stat(full).st_mode & 0xFFFF) << 16
                with open(full, "rb") as f:
                    zf.writestr(info, f.read())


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

    entries = []
    for name in sorted(os.listdir(src_root)):
        skill_dir = os.path.join(src_root, name)
        skill_md = os.path.join(skill_dir, "SKILL.md")
        if not os.path.isdir(skill_dir) or not os.path.isfile(skill_md):
            continue
        zip_name = name + ".zip"
        zip_path = os.path.join(dst_root, zip_name)
        zip_skill(skill_dir, zip_path, name)

        fm = parse_front_matter(open(skill_md, encoding="utf-8").read())
        display = fm_scalar(fm, "display-name") or fm_scalar(fm, "name") or name
        size_kb = os.path.getsize(zip_path) / 1024
        entries.append((display, zip_name, size_kb))

    # 清理上游已移除技能对应的旧 zip
    valid_zips = {e[1] for e in entries}
    for filename in os.listdir(dst_root):
        if filename.endswith(".zip") and filename not in valid_zips:
            os.remove(os.path.join(dst_root, filename))

    stamp = datetime.now(timezone(timedelta(hours=8))).strftime("%Y-%m-%d")
    lines = ["## 可下载技能", ""]
    if entries:
        for display, zip_name, size_kb in entries:
            lines.append(
                "- **{}**：[{}]({})（{:.1f} KB，含 `SKILL.md`、`references/`、`assets/`）".format(
                    display, zip_name, zip_name, size_kb
                )
            )
    else:
        lines.append("暂无可下载技能。")
    lines.append("")
    lines.append("> 最近同步：{}，由 Snail.NET 仓库自动打包更新。".format(stamp))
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
    print("已打包: {}".format(", ".join(e[1] for e in entries) or "(无)"))
    print("已更新: {}".format(index_path))


if __name__ == "__main__":
    main()
