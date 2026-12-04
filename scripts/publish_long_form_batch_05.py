#!/usr/bin/env python3
"""Preflight and generate Batch 5 long reads, after Batches 1–4."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SLUGS = (
    "the-hidden-complexity-of-a-save-game",
    "the-technology-behind-seamless-worlds",
    "the-aaa-production-trap",
    "the-death-of-the-finished-game",
    "why-mobile-gaming-deserves-better",
)
PREREQUISITES = (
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
)


def run(script, *args):
    subprocess.run(
        [sys.executable, str(ROOT / "scripts" / script), *map(str, args)],
        cwd=ROOT, check=True,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true", help="Validate sources without generating pages.")
    args = parser.parse_args()
    entries = json.loads((ROOT / "content/articles.json").read_text(encoding="utf-8"))
    registered = {entry["slug"] for entry in entries}
    missing = [
        slug for slug in PREREQUISITES
        if slug not in registered or not (ROOT / "stories" / slug / "index.html").is_file()
    ]
    if missing:
        parser.error("Publish Batches 1–4 first, and merge their latest commits into this branch. "
                     "Missing registered pages: " + ", ".join(missing))
    existing = [
        slug for slug in SLUGS
        if slug in registered or (ROOT / "stories" / slug / "index.html").exists()
    ]
    if existing:
        parser.error("Already present or partially generated: " + ", ".join(existing)
                     + ". Inspect the existing files before retrying; nothing has been changed.")

    # The existing publisher prepends homepage cards.
    files = [ROOT / "content" / "drafts" / f"{slug}.md" for slug in reversed(SLUGS)]
    for path in files:
        run("add_article.py", path, "--dry-run")
    if args.dry_run:
        print("Batch 5 preflight passed; no pages generated.")
        return

    snapshot = "content/articles-edit.md"
    status = subprocess.run(
        ["git", "status", "--porcelain", "--", snapshot],
        cwd=ROOT, check=True, capture_output=True, text=True,
    )
    if status.stdout.strip():
        parser.error(f"{snapshot} has local changes. Import or save those edits before publishing.")

    for path in files:
        run("add_article.py", path)
    run("export_articles.py", "--overwrite")
    run("test_article_rendering.py")
    run("test_article_exchange.py")
    print("Batch 5 generated and article tests passed. Review the diff before committing.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, subprocess.CalledProcessError) as exc:
        sys.exit(f"Batch 5 stopped: {exc}. Inspect the working tree before retrying.")
