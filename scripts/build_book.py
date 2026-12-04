#!/usr/bin/env python3
"""Assemble a separate book manuscript from approved Fourth Frame sources.

Writes a Markdown reading/editing edition with local illustrations and collected
chapter endnotes. Never rewrites web drafts or publishes the manuscript online.
"""
import argparse
import json
from pathlib import Path
import re
import shutil
import sys

from add_article import parse_markdown, render_body

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "content/book"
BASE = "https://peterdsouza247.github.io/4thframe/"


def build():
    book = json.loads((BOOK / "book.json").read_text(encoding="utf-8"))
    edits = json.loads((BOOK / "chapter-edits.json").read_text(encoding="utf-8"))
    chapters = [c for part in book["parts"] for c in part["chapters"]]
    slugs = [c["slug"] for c in chapters]
    if len(slugs) != 25 or len(set(slugs)) != 25 or set(slugs) != set(edits):
        raise ValueError("Book must contain all 25 distinct edited chapters.")
    sections = [
        "# " + book["title"],
        "## " + book["subtitle"],
        book["author"],
        "*Developmental manuscript — author review edition*",
        "# Contents",
        "Introduction: The Distance Between Working and Wonderful",
    ]
    index = 0
    for i, part in enumerate(book["parts"], 1):
        if i > 1:
            sections.append(f"Interlude {i - 1}")
        sections.append("**" + part["title"] + "**")
        for chapter in part["chapters"]:
            index += 1
            sections.append(f"{index}. {chapter['title']}")
    sections += ["Conclusion: A Place Worth Returning To", "Chapter endnotes"]

    assets = {}
    notes = []
    words = 0

    def image_paths(text):
        def replace(match):
            name = match[1]
            if name.startswith("../../assets/images/"):
                source = ROOT / name.removeprefix("../../")
            elif name.startswith("illustrations/"):
                source = BOOK / name
            else:
                raise ValueError("Unexpected book image: " + name)
            if not source.is_file():
                raise ValueError("Missing illustration: " + str(source))
            if source.name in assets and assets[source.name] != source:
                raise ValueError("Duplicate illustration name: " + source.name)
            assets[source.name] = source
            return "](illustrations/" + source.name
        return re.sub(r"\]\(((?:\.\./\.\./assets/images/|illustrations/)[^\s)]+)", replace, text)

    def read_section(name):
        return image_paths((BOOK / name).read_text(encoding="utf-8").strip())

    sections.append(read_section("introduction.md"))
    number = 0
    for part_index, part in enumerate(book["parts"], 1):
        if part_index > 1:
            sections.append(read_section(f"interlude-{part_index - 1}.md"))
        sections.append(read_section(part["intro"]))
        for chapter in part["chapters"]:
            number += 1
            slug = chapter["slug"]
            meta, body = parse_markdown((ROOT / "content/drafts" / (slug + ".md")).read_text(encoding="utf-8"))
            if meta["slug"] != slug:
                raise ValueError("Chapter source mismatch: " + slug)
            for before, after in edits[slug]:
                if body.count(before) != 1:
                    raise ValueError(f"{slug}: editorial anchor changed; review the book edit: {before[:100]}")
                body = body.replace(before, after, 1)
            # Native rendering validates the source-note and spoiler structure before conversion.
            render_body(body)
            body = re.sub(r"^\[TOC\]\s*$", "", body, flags=re.M)
            definitions = re.findall(r"^\[\^(\d+)\]: (.+)$", body, flags=re.M)
            prose = re.sub(r"^\[\^\d+\]: .+$", "", body, flags=re.M).strip()
            refs = set(re.findall(r"\[\^(\d+)\]", prose))
            if refs != {key for key, _ in definitions} or len(definitions) != len(refs):
                raise ValueError("Mismatched chapter endnotes: " + slug)
            prose = re.sub(r"\[\^(\d+)\]", lambda m: f"[{number}.{m[1]}]", prose)
            # Convert web disclosure widgets into explicit printed spoiler warnings.
            prose = re.sub(r"^:::spoilers (.+)$", r"**Spoiler warning: \1**", prose, flags=re.M)
            prose = re.sub(r"^:::$", "**End of spoiler discussion.**", prose, flags=re.M)
            prose = re.sub(r"\n{3,}", "\n\n", prose)
            prose = image_paths(prose)
            prose = prose.replace("](../../stories/", "](" + BASE + "stories/")
            sections.extend([f"# Chapter {number}: {chapter['title']}", prose, chapter["bridge"]])
            words += len(prose.split()) + len(chapter["bridge"].split())
            notes.append(f"## Chapter {number}: {chapter['title']}")
            for key, definition in definitions:
                definition = definition.replace("](../../", "](" + BASE)
                notes.append(f"**[{number}.{key}]** {definition}")
    sections.append(read_section("conclusion.md"))
    sections.extend(["# Chapter endnotes", *notes])
    manuscript = "\n\n".join(sections) + "\n"
    if "[TOC]" in manuscript or re.search(r"^:::spoilers|^:::$", manuscript, flags=re.M):
        raise ValueError("Unconverted web-only syntax.")
    return manuscript, assets, dict(chapters=number, chapter_words=words,
                                    manuscript_words=len(manuscript.split()),
                                    endnotes=sum(n.startswith("**[") for n in notes),
                                    illustrations=len(assets))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / ".book-build")
    parser.add_argument("--check", action="store_true", help="Validate assembly without writing files")
    args = parser.parse_args()
    manuscript, assets, stats = build()
    if not args.check:
        output = args.output.resolve()
        output.mkdir(parents=True, exist_ok=True)
        (output / "illustrations").mkdir(exist_ok=True)
        for name, source in assets.items():
            shutil.copyfile(source, output / "illustrations" / name)
        (output / "the-science-of-play.md").write_text(manuscript, encoding="utf-8")
        (output / "build-report.json").write_text(json.dumps(stats, indent=2) + "\n", encoding="utf-8")
        print("Manuscript:", output / "the-science-of-play.md")
    print(json.dumps(stats, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError) as exc:
        sys.exit(f"build_book: {exc}")
