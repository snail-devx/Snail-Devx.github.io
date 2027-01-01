#!/usr/bin/env python3
"""从上游仓库 git 历史中提取每个技能目录的提交消息，供 prepare-skills.py 写入 Pages 技能文档。

用法：
    python scripts/collect-skill-commits.py <上游仓库根> <Pages skills 目录> \
        [--source-repo owner/repo] [--out path]

输出 JSON：
    {
      "source_repo": "snail-devx/Snail.NET",
      "head_commit": "<完整 SHA>",
      "skills": {"snail-net": ["9a5221f docs: 新增 ..."]}
    }

范围规则：
    - 若清单中记录了上次同步的 last_source_commit，则取该提交..HEAD 之间触碰 skills/<name>/ 的提交。
    - 首次同步（无记录）或该提交已不在历史中时，取最近一次触碰 skills/<name>/ 的提交。
"""

import argparse
import json
import os
import subprocess
import sys

MANIFEST = ".skills-manifest.json"
DEFAULT_SOURCE = "snail-devx/Snail.NET"


def git(repo, *args):
    try:
        return subprocess.check_output(
            ["git", "-C", repo] + list(args),
            text=True,
            encoding="utf-8",
            stderr=subprocess.DEVNULL,
        ).strip()
    except (subprocess.CalledProcessError, OSError):
        return ""


def main():
    parser = argparse.ArgumentParser(description="采集上游技能目录的提交消息")
    parser.add_argument("upstream_repo", help="上游仓库根目录（含 .git 与 skills/）")
    parser.add_argument("pages_skills", help="Pages 仓库 skills 目录")
    parser.add_argument("--source-repo", default=DEFAULT_SOURCE, help="来源仓库 owner/name")
    parser.add_argument("--out", help="输出 JSON 文件路径；省略则打印到 stdout")
    args = parser.parse_args()

    upstream_repo = os.path.abspath(args.upstream_repo)
    skills_dir = os.path.join(upstream_repo, "skills")
    if not os.path.isdir(skills_dir):
        print("上游 skills 目录不存在: {}".format(skills_dir), file=sys.stderr)
        sys.exit(1)

    manifest = {}
    manifest_path = os.path.join(args.pages_skills, MANIFEST)
    if os.path.isfile(manifest_path):
        try:
            with open(manifest_path, encoding="utf-8") as f:
                manifest = json.load(f)
        except (ValueError, OSError):
            manifest = {}

    last = None
    if isinstance(manifest, dict) and "sources" in manifest:
        src = manifest.get("sources", {}).get(args.source_repo, {})
        if isinstance(src, dict):
            last = src.get("last_source_commit")

    head = git(upstream_repo, "rev-parse", "HEAD")
    if head and last:
        if not git(upstream_repo, "cat-file", "-e", last + "^{commit}"):
            last = None

    skill_commits = {}
    for name in sorted(os.listdir(skills_dir)):
        if not os.path.isfile(os.path.join(skills_dir, name, "SKILL.md")):
            continue
        rel = "skills/" + name.replace(os.sep, "/")
        log_args = ["log", "--format=%h %s"]
        log_args.append("{}..HEAD".format(last) if last else "-1")
        log_args += ["--", rel]
        output = git(upstream_repo, *log_args)
        skill_commits[name] = [line.strip() for line in output.splitlines() if line.strip()]

    result = {
        "source_repo": args.source_repo,
        "head_commit": head,
        "skills": skill_commits,
    }
    payload = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.out:
        with open(args.out, "w", encoding="utf-8", newline="\n") as f:
            f.write(payload)
        print("已写入: {}".format(args.out))
    else:
        sys.stdout.write(payload)


if __name__ == "__main__":
    main()
