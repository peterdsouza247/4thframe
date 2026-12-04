#!/usr/bin/env python3
"""Materialise the reviewed voice-pass edits with the normal article importer.

This is a one-time, branch-local editorial operation. It refuses stale snapshots,
unrelated pending bulk edits and a scope other than the approved 31 articles.
"""
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

import export_articles as exchange
import import_articles as importer
from add_article import parse_markdown, render_body
from prepare_publication import verify_outputs

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"
SNAPSHOT = CONTENT / "articles-edit.md"
PAYLOADS = [CONTENT / "editorial" / f"voice-pass-{i:02}.json" for i in range(1, 4)]
AI_SLUG = "ai-can-build-a-game-can-it-make-one-fun"
GENERAL_RELATED = [
    "why-making-a-video-game-is-so-difficult",
    "when-the-optimal-way-to-play-is-the-least-fun",
    "the-death-of-the-finished-game",
    "what-independent-developers-can-learn-from-aaa-studios",
]


def run(script, *args):
    subprocess.run([sys.executable, str(ROOT / "scripts" / script), *args],
                   cwd=ROOT, check=True)


def main():
    book = json.loads((CONTENT / "book/book.json").read_text(encoding="utf-8"))
    core = {c["slug"] for p in book["parts"] for c in p["chapters"]}
    further = {c["slug"] for c in book["further_reading"]}
    assert len(core) == 25 and len(further) == 6 and not core & further
    expected = core | further
    edits = {}
    for path in PAYLOADS:
        group = json.loads(path.read_text(encoding="utf-8"))
        if edits.keys() & group.keys():
            raise ValueError("Duplicate editorial slug")
        edits.update(group)
    if edits.keys() != expected:
        raise ValueError("Editorial scope must be exactly the 31 approved essays")

    # Do not discard any edits that were prepared in the bulk editor.
    saved = importer.read_bundle(SNAPSHOT.read_text(encoding="utf-8-sig"))
    for slug, entry in saved.items():
        if exchange.edit_digest(entry["fields"], entry["body"]) != entry["marker"]["edit_sha256"]:
            raise ValueError(f"Unimported bulk-editor changes: {slug}")

    fresh = exchange.bundle(ROOT)
    live = importer.read_bundle(fresh)
    for slug, revision in edits.items():
        original = live[slug]
        if revision["marker"] != original["marker"]:
            raise ValueError(f"Published article changed since editorial review: {slug}")
        if set(revision["fields"]) != set(exchange.FIELDS):
            raise ValueError(f"Invalid metadata in {slug}")
        if revision["fields"] != original["fields"]:
            raise ValueError(f"Unexpected SEO metadata change in {slug}")
        if revision["body"] == original["body"]:
            raise ValueError(f"No prose edit for {slug}")
        # Validate all 31 Markdown bodies before writing anything.
        render_body(revision["body"])

    # Preserve the official bulk-editor format, including all untouched entries.
    markers = list(exchange.START.finditer(fresh))
    parts = [fresh[:markers[0].start()]]
    for i, match in enumerate(markers):
        slug = json.loads(match[1])["slug"]
        end = markers[i + 1].start() if i + 1 < len(markers) else len(fresh)
        if slug not in edits:
            parts.append(fresh[match.start():end])
            continue
        revision = edits[slug]
        lines = [match[0], "---"]
        lines.extend(key + ": " + json.dumps(revision["fields"][key], ensure_ascii=False)
                     for key in exchange.FIELDS)
        lines.extend(["---", "", revision["body"], "", exchange.END, "", ""])
        parts.append("\n".join(lines))
    with tempfile.TemporaryDirectory(prefix="fourth-frame-voice-pass-") as directory:
        bundle = Path(directory) / "edited.md"
        bundle.write_text("".join(parts), encoding="utf-8")
        changed = importer.apply_bundle(ROOT, bundle)
        if set(changed) != expected:
            raise ValueError("Importer did not apply the complete 31-article selection")

    # Keep the general AI essay separate from personal project case studies,
    # without removing technical or rights-related disclosures elsewhere.
    registry_path = CONTENT / "articles.json"
    registry = json.loads(registry_path.read_text(encoding="utf-8"))
    ai = next(entry for entry in registry if entry["slug"] == AI_SLUG)
    ai["related"] = GENERAL_RELATED
    registry_path.write_text(json.dumps(registry, ensure_ascii=False, indent=2) + "\n",
                             encoding="utf-8")
    for path in exchange.sources(ROOT, AI_SLUG):
        meta, body = parse_markdown(path.read_text(encoding="utf-8"))
        meta["related"] = GENERAL_RELATED
        path.write_text(importer.source_text(meta, body), encoding="utf-8")

    run("build_content.py")
    run("export_articles.py", "--overwrite")
    verify_outputs([])
    result = importer.read_bundle(SNAPSHOT.read_text(encoding="utf-8"))
    if result.keys() != live.keys():
        raise ValueError("Article inventory changed during the voice pass")
    for slug, original in live.items():
        if slug not in expected and (result[slug]["fields"] != original["fields"]
                                    or result[slug]["body"] != original["body"]):
            raise ValueError(f"Unrelated article changed: {slug}")
    for slug in expected:
        if result[slug]["body"] == live[slug]["body"]:
            raise ValueError(f"Live copy was not updated: {slug}")
    if re.search(r"\b(?:Harrowick|Stancebreaker|EPOC|Socialite)\b",
                 result[AI_SLUG]["body"], re.I):
        raise ValueError("Personal game names remain in the general AI essay")

    run("test_article_rendering.py")
    run("test_article_exchange.py")
    run("test_reviews.py")
    run("test_book_discovery.py")
    run("build_book.py", "--check")
    print("Validated all 31 revised articles, search metadata and book assembly.")


if __name__ == "__main__":
    main()
