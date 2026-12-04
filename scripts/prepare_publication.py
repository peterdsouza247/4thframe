#!/usr/bin/env python3
"""Generate selected new articles and refresh the committed static site.

Run in a clean checkout. Existing registered HTML remains authoritative; only
explicitly selected, unregistered draft sources are rendered as new pages.
The caller must review and commit the resulting changes.
"""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

from add_article import parse_markdown, render_body
from export_articles import edit_digest
from import_articles import read_bundle

ROOT = Path(__file__).resolve().parents[1]
PROGRAMME = (
    "ai-can-build-a-game-can-it-make-one-fun",
    "why-we-care-about-people-who-dont-exist",
    "the-anatomy-of-perfect-combat",
    "the-tyranny-of-convenience",
    "do-we-actually-own-our-video-games",
    "why-some-games-feel-like-coming-home",
    "the-psychology-of-loot",
    "why-we-keep-starting-games-we-never-finish",
    "escapism-when-is-it-healthy",
    "can-a-video-game-make-us-better-people",
    "the-illusion-of-intelligence",
    "the-stubborn-problem-of-shader-stutter",
    "the-engineering-of-a-living-world",
    "how-video-games-manipulate-time",
    "the-architecture-of-a-roguelike",
    "when-the-optimal-way-to-play-is-the-least-fun",
    "the-art-of-making-players-feel-powerful",
    "the-beauty-of-being-lost",
    "the-illusion-of-choice",
    "the-art-of-wasting-the-players-time",
    "the-hidden-complexity-of-a-save-game",
    "the-technology-behind-seamless-worlds",
    "the-aaa-production-trap",
    "the-death-of-the-finished-game",
    "why-mobile-gaming-deserves-better",
)


def run(script, *args):
    subprocess.run(
        [sys.executable, str(ROOT / "scripts" / script), *map(str, args)],
        cwd=ROOT, check=True,
    )


def ensure_clean_checkout():
    status = subprocess.check_output(
        ["git", "status", "--porcelain", "--untracked-files=all"], cwd=ROOT, text=True
    )
    if status.strip():
        raise ValueError("Start from a clean checkout. Commit or preserve local edits first.")


def protect_bulk_edits():
    snapshot = ROOT / "content/articles-edit.md"
    if not snapshot.exists():
        return
    entries = read_bundle(snapshot.read_text(encoding="utf-8-sig"))
    edited = [
        slug for slug, entry in entries.items()
        if edit_digest(entry["fields"], entry["body"]) != entry["marker"]["edit_sha256"]
    ]
    if edited:
        raise ValueError("Unimported bulk-editor changes: " + ", ".join(edited)
                         + ". Import or preserve them before refreshing the snapshot.")


def plan(selection, registered):
    """Validate all selected sources before writes; order dependencies first."""
    if selection == "rebuild":
        return []
    if selection == "programme":
        # Match the five existing batch helpers: reverse each five-card group.
        requested = [slug for i in range(0, len(PROGRAMME), 5)
                     for slug in reversed(PROGRAMME[i:i + 5])]
    else:
        requested = list(reversed([x.strip() for x in selection.split(",")]))
    if not requested or any(not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", x) for x in requested):
        raise ValueError("Select 'programme', 'rebuild', or comma-separated article slugs.")
    if len(requested) != len(set(requested)):
        raise ValueError("Duplicate selected article slug.")

    from editorial_visibility import hidden_slugs, require_public
    if selection == 'programme':
        requested = [s for s in requested if s not in hidden_slugs(ROOT)]
    pending = {}
    for slug in requested:
        require_public(slug, ROOT)
        page = ROOT / "stories" / slug / "index.html"
        if slug in registered:
            if not page.is_file():
                raise ValueError(f"Registered article has no page: {slug}")
            print(f"Already published; preserving live HTML: {slug}", flush=True)
            continue
        if page.exists():
            raise ValueError(f"Unregistered HTML already exists: {slug}")
        source = ROOT / "content/drafts" / f"{slug}.md"
        if not source.is_file():
            raise ValueError(f"Missing {source.relative_to(ROOT)}. Merge its source PR first.")
        meta, body = parse_markdown(source.read_text(encoding="utf-8-sig"))
        if meta["slug"] != slug:
            raise ValueError(f"Source filename/slug mismatch: {slug}")
        related = [s for s in meta.get("related", []) if s not in hidden_slugs(ROOT)]
        if len(related) != len(set(related)) or slug in related:
            raise ValueError(f"Invalid related articles: {slug}")
        markup = render_body(body)
        for image in re.findall(r'<img src="([^"]+)"', markup):
            if not (page.parent / image).resolve().is_file():
                raise ValueError(f"Missing local image for {slug}: {image}")
        pending[slug] = (source, set(related))

    available = set(registered)
    ordered = []
    while pending:
        slug = next((key for key, (_, deps) in pending.items() if deps <= available), None)
        if slug is None:
            missing = {key: sorted(deps - available) for key, (_, deps) in pending.items()}
            raise ValueError(f"Missing or cyclic article dependencies: {missing}")
        source, _ = pending.pop(slug)
        ordered.append(source)
        available.add(slug)
    return ordered


def verify_outputs(ordered):
    entries = json.loads((ROOT / "content/articles.json").read_text(encoding="utf-8"))
    search = json.loads((ROOT / "search-index.json").read_text(encoding="utf-8"))
    registered = [entry["slug"] for entry in entries]
    urls = [entry["url"] for entry in search]
    if len(registered) != len(set(registered)) or len(urls) != len(set(urls)):
        raise ValueError("Duplicate registry or search entries after generation.")
    sitemap = {node.text for node in ET.parse(ROOT / "sitemap.xml").getroot().iter(
        "{http://www.sitemaps.org/schemas/sitemap/0.9}loc")}
    home = (ROOT / "index.html").read_text(encoding="utf-8")
    for slug in registered:
        relative = f"stories/{slug}/"
        if not (ROOT / relative / "index.html").is_file() or relative not in urls:
            raise ValueError(f"Missing article HTML or search entry: {slug}")
    for source in ordered:
        slug = source.stem
        relative = f"stories/{slug}/"
        if slug not in registered or relative not in home or not any(
                url and url.endswith("/" + relative) for url in sitemap):
            raise ValueError(f"New article missing from registry, homepage or sitemap: {slug}")
    print(f"Verified {len(registered)} registered pages and their search entries.", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--articles", default="programme",
                        help="programme, rebuild, or comma-separated draft slugs")
    parser.add_argument("--plan-only", action="store_true", help="Preflight without writing")
    args = parser.parse_args()
    ensure_clean_checkout()
    protect_bulk_edits()
    entries = json.loads((ROOT / "content/articles.json").read_text(encoding="utf-8"))
    registered = {entry["slug"] for entry in entries}
    if len(registered) != len(entries):
        raise ValueError("Duplicate registry slugs")
    ordered = plan(args.articles.strip(), registered)
    print(f"New articles: {len(ordered)}", flush=True)
    for source in ordered:
        print(source.relative_to(ROOT), flush=True)
    if args.plan_only:
        return

    for source in ordered:
        run("add_article.py", source, "--dry-run")
        run("add_article.py", source)
    run("build_content.py")
    run("export_articles.py", "--overwrite")
    verify_outputs(ordered)
    run("test_prepare_publication.py")
    run("test_article_rendering.py")
    run("test_article_exchange.py")
    run("test_reviews.py")
    print("Generation and native tests passed. Review the generated diff.", flush=True)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError, subprocess.CalledProcessError) as exc:
        sys.exit(f"prepare_publication: {exc}")
