#!/usr/bin/env python3
"""将 Snail.NET/docs 同步过来的原始 API Markdown 加工为 just-the-docs 页面。

用法：python scripts/prepare-api-docs.py [docs/Snail.NET]

完成三件事：
  1. 按源码目录树为每个无 README 的目录生成 index.md 导航页，使侧边栏完整镜像目录层级；
  2. 为每个 .md 注入/重写 front matter：
     - 目录节点 title 用「父目录 / 本目录」（包内唯一），所有非顶层页面统一 ancestor: <包名>
       消歧跨包同名目录（just-the-docs 递归导航按 parent + ancestor 确定归属）；
     - 类型文档 nav_exclude 不再设置，全部出现在侧边栏；
  3. 把正文中的 .md 相对链接改写为 .html。

可重复执行（幂等）：每次重建 front matter 与目录导航页，不依赖上一次加工结果。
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
NEEDS_QUOTE_RE = re.compile(r"[:#\[\]{}\",'&*!|>%@`\\\s]")


def yaml_scalar(value):
    """YAML 安全标量：含特殊字符或空格时加双引号。"""
    if not value or NEEDS_QUOTE_RE.search(value):
        return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'
    return value


def front_matter(title, parent, nav_order=None, ancestor=None, has_toc=None, search_exclude=False):
    lines = ["---", "layout: default", f"title: {yaml_scalar(title)}", f"parent: {yaml_scalar(parent)}"]
    if ancestor is not None:
        lines.append(f"ancestor: {yaml_scalar(ancestor)}")
    if nav_order is not None:
        lines.append(f"nav_order: {nav_order}")
    if has_toc is False:
        lines.append("has_toc: false")
    if search_exclude:
        lines.append("search_exclude: true")
    lines.append("---")
    return "\n".join(lines) + "\n\n"


def strip_front_matter(text):
    match = FRONT_MATTER_RE.match(text)
    return text[match.end():] if match else text


def write_markdown(path, title, parent, body, nav_order=None, ancestor=None,
                   has_toc=None, search_exclude=False):
    body = LINK_RE.sub(r"\1.html", strip_front_matter(body).lstrip("\r\n"))
    fm = front_matter(title, parent, nav_order, ancestor, has_toc, search_exclude)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(fm + body)


def render_dir_index(pkg, rel, subdirs, md_files):
    """为无 README 的目录生成简短导航页正文。"""
    lines = [f"# {rel.replace('/', ' / ')}" if rel else f"# {pkg}", ""]
    if rel:
        lines.append(f"对应源码目录 `src/{pkg}/{rel}`。")
    lines.append("")

    if subdirs:
        lines.extend(["## 子目录", ""])
        for d in subdirs:
            lines.append(f"- [{d}]({d}/)")
        lines.append("")

    if md_files:
        lines.extend(["## 类型文档", ""])
        for name in md_files:
            lines.append(f"- [{name[:-3]}]({name[:-3]}.html)")
        lines.append("")

    return "\n".join(lines)


def walk_dir(abs_dir, pkg, rel_parts, parent_title, source_rel):
    """递归处理包内目录，生成目录节点与类型文档的 front matter。"""
    entries = sorted(os.listdir(abs_dir))
    subdirs = [d for d in entries if os.path.isdir(os.path.join(abs_dir, d))]
    md_files = [
        f for f in entries
        if f.endswith(".md") and f != "index.md" and not (rel_parts == [] and f == "README.md")
    ]

    order = 1
    for d in subdirs:
        dir_abs = os.path.join(abs_dir, d)
        child_rel_parts = rel_parts + [d]
        # 包内唯一标题：一级目录用自身名，更深层用「父目录 / 本目录」
        title = d if len(rel_parts) == 0 else f"{rel_parts[-1]} / {d}"
        child_source_rel = f"{source_rel}/{d}" if source_rel else d

        child_entries = sorted(os.listdir(dir_abs))
        child_subdirs = [x for x in child_entries if os.path.isdir(os.path.join(dir_abs, x))]
        child_md_files = [x for x in child_entries if x.endswith(".md") and x != "index.md"]

        readme = os.path.join(dir_abs, "README.md")
        if os.path.isfile(readme):
            with open(readme, encoding="utf-8") as f:
                body = f.read()
            write_markdown(readme, title, parent_title, body,
                           nav_order=order, ancestor=pkg, has_toc=False)
        else:
            index = os.path.join(dir_abs, "index.md")
            body = render_dir_index(pkg, "/".join(child_rel_parts), child_subdirs, child_md_files)
            write_markdown(index, title, parent_title, body,
                           nav_order=order, ancestor=pkg, has_toc=False, search_exclude=True)

        walk_dir(dir_abs, pkg, child_rel_parts, title, child_source_rel)
        order += 1

    for name in md_files:
        path = os.path.join(abs_dir, name)
        with open(path, encoding="utf-8") as f:
            body = f.read()
        write_markdown(path, name[:-3], parent_title, body,
                       nav_order=order, ancestor=pkg)
        order += 1


def main():
    count = 0

    # 顶层 README.md → API 总索引
    top_readme = os.path.join(ROOT, "README.md")
    if os.path.isfile(top_readme):
        with open(top_readme, encoding="utf-8") as f:
            body = f.read()
        write_markdown(top_readme, "API 总索引", PARENT, body,
                       nav_order=1, has_toc=False)
        count += 1

    for idx, pkg in enumerate(PACKAGES):
        pkg_dir = os.path.join(ROOT, pkg)
        if not os.path.isdir(pkg_dir):
            continue

        readme = os.path.join(pkg_dir, "README.md")
        if os.path.isfile(readme):
            with open(readme, encoding="utf-8") as f:
                body = f.read()
            write_markdown(readme, pkg, PARENT, body,
                           nav_order=2 + idx, has_toc=False)
            count += 1

        walk_dir(pkg_dir, pkg, [], pkg, "")
        count += sum(1 for _, _, files in os.walk(pkg_dir) for name in files
                     if name.endswith(".md") and name != "index.md")

    print(f"processed {count} markdown files under {ROOT}")


if __name__ == "__main__":
    main()
