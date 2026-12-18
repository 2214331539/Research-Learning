#!/usr/bin/env python3
"""为一个新学科生成学科篇骨架，并把它登记到导航栏和学科总览表。

用法：
    python scripts/new_field.py <slug> <学科名> --maintainer <GitHub 用户名>

例子：
    python scripts/new_field.py biology 生物 --maintainer octocat
    python scripts/new_field.py economics 经济学 --maintainer octocat

脚本会：
  1. 把 templates/field/ 下的六页模板复制到 docs/fields/<slug>/
  2. 在 mkdocs.yml 的导航里加入（或替换占位页为）该学科的六页
  3. 在 docs/fields/index.md 的学科总览表里加入（或更新）该学科一行

如果 docs/fields/<slug>/ 只有一个「招募中」占位页，会直接用模板替换它；
如果已经有正式内容，脚本会停下，除非加 --force。
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE_DIR = ROOT / "templates" / "field"
FIELDS_DIR = ROOT / "docs" / "fields"
MKDOCS = ROOT / "mkdocs.yml"
FIELDS_INDEX = FIELDS_DIR / "index.md"
NAV_MARKER = "# >>> new-field-marker"

PAGES = [
    ("", "index.md"),
    ("第 0 章 学术世界常识", "00-academic-basics.md"),
    ("第 1 章 读论文", "01-reading-papers.md"),
    ("第 2 章 选题与研究问题", "02-research-questions.md"),
    ("第 3 章 实验与工程", "03-experiments.md"),
    ("第 4 章 写作、投稿与审稿", "04-writing.md"),
    ("精选资料库", "resources.md"),
]


def fail(msg: str) -> None:
    print(f"错误：{msg}", file=sys.stderr)
    sys.exit(1)


def copy_templates(slug: str, name: str, maintainer: str, force: bool) -> None:
    target = FIELDS_DIR / slug
    existing = sorted(p.name for p in target.glob("*.md")) if target.exists() else []
    if existing and existing != ["index.md"] and not force:
        fail(f"docs/fields/{slug}/ 已经有内容（{', '.join(existing)}）。确认要覆盖请加 --force。")
    target.mkdir(parents=True, exist_ok=True)
    maintainer_link = f"[@{maintainer}](https://github.com/{maintainer})"
    for _, filename in PAGES:
        text = (TEMPLATE_DIR / filename).read_text(encoding="utf-8")
        text = text.replace("{{FIELD_NAME}}", name).replace("{{MAINTAINER}}", maintainer_link)
        (target / filename).write_text(text, encoding="utf-8")
    print(f"已生成 docs/fields/{slug}/ 下的 {len(PAGES)} 个页面")


def nav_block(slug: str, name: str, indent: str) -> list[str]:
    child = indent + "    "
    lines = [f"{indent}- {name}:\n"]
    for title, filename in PAGES:
        path = f"fields/{slug}/{filename}"
        lines.append(f"{child}- {title}: {path}\n" if title else f"{child}- {path}\n")
    return lines


def update_nav(slug: str, name: str) -> None:
    lines = MKDOCS.read_text(encoding="utf-8").splitlines(keepends=True)
    if any(f"fields/{slug}/00-academic-basics.md" in line for line in lines):
        print("mkdocs.yml 里已有该学科的完整导航，跳过")
        return
    stub = f"fields/{slug}/index.md"
    for i, line in enumerate(lines):
        if stub in line and line.lstrip().startswith("- "):
            indent = line[: len(line) - len(line.lstrip())]
            lines[i : i + 1] = nav_block(slug, name, indent)
            MKDOCS.write_text("".join(lines), encoding="utf-8")
            print("已把 mkdocs.yml 里的占位页替换为完整导航")
            return
    for i, line in enumerate(lines):
        if NAV_MARKER in line:
            indent = line[: len(line) - len(line.lstrip())]
            lines[i:i] = nav_block(slug, name, indent)
            MKDOCS.write_text("".join(lines), encoding="utf-8")
            print("已在 mkdocs.yml 导航中加入该学科")
            return
    fail(f"在 mkdocs.yml 里找不到标记行「{NAV_MARKER}」，请手动添加导航。")


def update_fields_table(slug: str, name: str, maintainer: str) -> None:
    lines = FIELDS_INDEX.read_text(encoding="utf-8").splitlines(keepends=True)
    link = f"({slug}/index.md)"
    row = f"| {name} | 编写中 | [@{maintainer}](https://github.com/{maintainer}) | [进入]{link} |\n"
    for i, line in enumerate(lines):
        if link in line:
            lines[i] = row
            break
    else:
        # 插在第一张表（学科表）的最后一行之后
        in_table, last = False, None
        for i, line in enumerate(lines):
            if line.startswith("|"):
                in_table, last = True, i
            elif in_table:
                break
        if last is None:
            fail("在 docs/fields/index.md 里找不到学科表，请手动添加一行。")
        lines.insert(last + 1, row)
    FIELDS_INDEX.write_text("".join(lines), encoding="utf-8")
    print("已更新 docs/fields/index.md 的学科总览表")


def main() -> None:
    parser = argparse.ArgumentParser(description="生成新学科的学科篇骨架")
    parser.add_argument("slug", help="学科的英文短名，用作目录名，如 biology、materials-science")
    parser.add_argument("name", help="学科的中文显示名，如 生物")
    parser.add_argument("--maintainer", required=True, help="维护者的 GitHub 用户名")
    parser.add_argument("--force", action="store_true", help="覆盖已有内容")
    args = parser.parse_args()

    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", args.slug):
        fail("slug 只能包含小写字母、数字和连字符，例如 materials-science")
    if args.slug == "cs-ai":
        fail("cs-ai 已经存在，请直接编辑 docs/fields/cs-ai/")

    copy_templates(args.slug, args.name, args.maintainer, args.force)
    update_nav(args.slug, args.name)
    update_fields_table(args.slug, args.name, args.maintainer)
    print("\n完成。下一步：运行 `mkdocs serve` 本地预览，然后从第 0 章和资料库开始写。")


if __name__ == "__main__":
    main()
