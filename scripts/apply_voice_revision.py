#!/usr/bin/env python3
"""Apply the 31 reviewed drafts to live pages on the editorial PR branch.

The existing import/export pipeline remains responsible for rendering, source
synchronisation, search, sitemap and metadata. Refuse to overwrite independent
live edits or unimported bulk-editor changes. No direct main pushes.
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

ROOT = Path(__file__).resolve().parents[1]
ORIGINAL = "159c8dc4a43bf9b51937083aacc5b8fe1ceb2e91"
AI_ESSAY = "ai-can-build-a-game-can-it-make-one-fun"
PROJECTS = re.compile(r"\b(?:Harrowick|Stancebreaker|EPOC|Socialite|four (?:small |independent )?(?:games|projects))\b", re.I)
AI_PRODUCTION = re.compile(r"\b(?:generative (?:AI|tools)|AI[- ](?:assisted|generated|created|built|written|produced|developed|tools|art|code|assets)|ChatGPT|Codex|large language models?|LLMs?)\b", re.I)


def canonical(body):
    return exchange.blocks(exchange.Tree(render_body(body)).root).strip()


def target_slugs():
    book = json.loads((ROOT / "content/book/book.json").read_text(encoding="utf-8"))
    targets = [c["slug"] for part in book["parts"] for c in part["chapters"]]
    targets += [c["slug"] for c in book["further_reading"]]
    if len(targets) != 31 or len(set(targets)) != 31:
        raise ValueError("Expected exactly 31 distinct reviewed drafts")
    return targets


def replace_bundle_bodies(content, desired):
    # Preserve the importer-generated marker, fields, and all unrelated bodies.
    matches = list(exchange.START.finditer(content))
    seen = set()
    for m in reversed(matches):
        slug = json.loads(m[1])["slug"]
        if slug not in desired:
            continue
        end = content.index(exchange.END, m.end())
        section = content[m.end():end]
        delimiter = section.index("\n---\n", section.index("\n---\n") + 5) + 5
        content = (content[:m.end()] + section[:delimiter] + "\n" +
                   desired[slug] + "\n\n" + content[end:])
        seen.add(slug)
    if seen != set(desired):
        raise ValueError("Missing article section in current export")
    return content


def audit_project_mentions(entries):
    # Review candidates, including spoiler blocks and source notes. This is not
    # a licence/provenance classifier: never delete required disclosures blindly.
    candidates = []
    for slug, data in entries.items():
        text = "\n\n".join([*data["fields"].values(), data["body"]])
        if PROJECTS.search(text) and AI_PRODUCTION.search(text):
            candidates.append(slug)
    print("Article-level project/tool co-occurrences for editorial review:", candidates, flush=True)
    return candidates


def main():
    targets = target_slugs()
    snapshot = ROOT / "content/articles-edit.md"
    saved = importer.read_bundle(snapshot.read_text(encoding="utf-8-sig"))
    pending = [slug for slug, a in saved.items()
               if exchange.edit_digest(a["fields"], a["body"]) != a["marker"]["edit_sha256"]]
    if pending:
        raise ValueError("Unapplied bulk editor changes: " + ", ".join(pending))

    original_bundle = exchange.bundle(ROOT)
    live = importer.read_bundle(original_bundle)
    desired = {}
    revised_meta = {}
    for slug in targets:
        relative = f"content/drafts/{slug}.md"
        old = subprocess.check_output(["git", "show", f"{ORIGINAL}:{relative}"], cwd=ROOT, text=True)
        old_meta, old_body = parse_markdown(old)
        meta, body = parse_markdown((ROOT / relative).read_text(encoding="utf-8"))
        if old_meta["slug"] != slug or meta["slug"] != slug or slug not in live:
            raise ValueError("Missing or mismatched registered draft: " + slug)
        current = live[slug]["body"]
        new_canonical = canonical(body)
        if current == new_canonical:
            continue
        # The only planned metadata change is the AI essay's related-story selection.
        # Retain the live title, description, summary and deck.
        if {k: v for k, v in old_meta.items() if k != "related"} != {k: v for k, v in meta.items() if k != "related"}:
            raise ValueError("Unexpected source metadata change: " + slug)
        if current != canonical(old_body):
            raise ValueError("Live copy differs from original approved draft; resolve before replacing: " + slug)
        desired[slug] = body
        revised_meta[slug] = meta

    _, ai_body = parse_markdown((ROOT / f"content/drafts/{AI_ESSAY}.md").read_text(encoding="utf-8"))
    if PROJECTS.search(ai_body):
        raise ValueError("Named-project references remain in general AI essay")

    if not desired:
        print("All 31 revised pages already match their sources. No regeneration necessary.")
        audit_project_mentions(live)
        return

    registry = ROOT / "content/articles.json"
    before_registry = registry.read_text(encoding="utf-8")
    config = json.loads(before_registry)
    by_slug = {e["slug"]: e for e in config}
    for slug, meta in revised_meta.items():
        if slug == AI_ESSAY:
            related = meta["related"]
            if len(set(related)) != len(related) or slug in related or not set(related) <= by_slug.keys():
                raise ValueError("Invalid related stories in AI essay")
            by_slug[slug]["related"] = related
    if AI_ESSAY in revised_meta:
        registry.write_text(json.dumps(config, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    try:
        fresh = exchange.bundle(ROOT)
        revised = replace_bundle_bodies(fresh, desired)
        with tempfile.TemporaryDirectory(prefix="ff-voice-pass-") as tmp:
            incoming = Path(tmp) / "article-edits.md"
            incoming.write_text(revised, encoding="utf-8")
            changed = importer.apply_bundle(ROOT, incoming)
            if set(changed) != set(desired):
                raise ValueError("Importer applied an unexpected set of articles")
        final = exchange.bundle(ROOT)
        result = importer.read_bundle(final)
        if set(result) != set(live):
            raise ValueError("Article inventory changed during voice pass")
        for slug in result:
            if slug in desired:
                if result[slug]["body"] != canonical(desired[slug]):
                    raise ValueError("Revised page does not match intended body: " + slug)
            elif result[slug]["body"] != live[slug]["body"]:
                raise ValueError("Unrelated article body changed: " + slug)
            if result[slug]["fields"] != live[slug]["fields"]:
                raise ValueError("Existing SEO/header fields changed: " + slug)
        snapshot.write_text(final, encoding="utf-8")
        search = json.loads((ROOT / "search-index.json").read_text(encoding="utf-8"))
        urls = [row["url"] for row in search]
        if len(urls) != len(set(urls)) or any(f"stories/{slug}/" not in urls for slug in targets):
            raise ValueError("Missing or duplicate search entries")
        audit_project_mentions(result)
        print(f"Rendered {len(changed)} revised articles; preserved all other article bodies and metadata.", flush=True)
    except Exception:
        # A runner failure is never committed. Restore registry if the importer
        # failed before the generation completed; inspect local diff if run manually.
        registry.write_text(before_registry, encoding="utf-8")
        raise


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError, subprocess.CalledProcessError) as exc:
        sys.exit(f"apply_voice_revision: {exc}")
