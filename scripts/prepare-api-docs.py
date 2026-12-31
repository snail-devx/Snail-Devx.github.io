#!/usr/bin/env python3
"""将 Snail.NET/docs 同步过来的原始 API Markdown 加工为 just-the-docs 页面。

用法：python scripts/prepare-api-docs.py [docs/Snail.NET]
完成：为每个 .md 注入 front matter（导航归属），并把 .md 相对链接改写为 .html。
可重复执行（幂等）：已有 front matter 的文件不会重复注入。
"""

import os
import re
import sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "docs/Snail.NET")
PARENT = "Snail.NET"

# 包导航顺序：与顶层 README.md 的「各包文档」表格一致
PACKAGES = [
    "Snail",
    "Snail.Abstractions",
    "Snail.Aspect",
    "Snail.Elastic",
    "Snail.Logger",
    "Snail.Mongo",
    "Snail.MySql",
    "Snail.PostgreSql",
    "Snail.RabbitMQ",
    "Snail.Redis",
    "Snail.SqlCore",
    "Snail.Utilities",
    "Snail.WebApp",
]

LINK_RE = re.compile(r"(\]\([^)]*?)\.md(?=#[^)]*\)|\))")
FRONT_MATTER_RE = re.compile(r"\A---\r?\n.*?\r?\n---\r?\n", re.S)


def front_matter(title, nav_order=None, nav_exclude=False, has_toc=None):
    lines = [
        "---",
        "layout: default",
        f"title: {title}",
        f"parent: {PARENT}",
    ]
    if nav_order is not None:
        lines.append(f"nav_order: {nav_order}")
    if nav_exclude:
        lines.append("nav_exclude: true")
    if has_toc is False:
        lines.append("has_toc: false")
    lines.append("---")
    return "\n".join(lines) + "\n\n"


def process(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()

    rel = os.path.relpath(path, ROOT).replace("\\", "/")
    parts = rel.split("/")
    is_readme = parts[-1] == "README.md"
    is_top_readme = rel == "README.md"
    is_package_readme = is_readme and len(parts) == 2 and parts[0] in PACKAGES

    if not FRONT_MATTER_RE.match(text):
        if is_top_readme:
            fm = front_matter("API 总索引", nav_order=1, has_toc=False)
        elif is_package_readme:
            fm = front_matter(parts[0], nav_order=2 + PACKAGES.index(parts[0]), has_toc=False)
        elif is_readme:
            fm = front_matter(parts[0], nav_exclude=True)
        else:
            fm = front_matter(os.path.splitext(parts[-1])[0], nav_exclude=True)
        text = fm + text.lstrip("\r\n")

    text = LINK_RE.sub(r"\1.html", text)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main():
    count = 0
    for root, _, files in os.walk(ROOT):
        for name in files:
            if name.endswith(".md") and name != "index.md":
                process(os.path.join(root, name))
                count += 1
    print(f"processed {count} markdown files under {ROOT}")


if __name__ == "__main__":
    main()
