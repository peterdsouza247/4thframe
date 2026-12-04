#!/usr/bin/env python3
"""Preflight and generate the five first-batch long reads with the existing publisher."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
# The publisher prepends new cards, so insert in reverse editorial order.
SLUGS = (
    "ai-can-build-a-game-can-it-make-one-fun",
    "why-we-care-about-people-who-dont-exist",
    "the-anatomy-of-perfect-combat",
    "the-tyranny-of-convenience",
    "do-we-actually-own-our-video-games",
)


def run(script, *args):
    subprocess.run(
        [sys.executable, str(ROOT / "scripts" / script), *map(str, args)],
        cwd=ROOT,
        check=True,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true", help="Validate all sources without generating pages.")
    args = parser.parse_args()

    entries = json.loads((ROOT / "content/articles.json").read_text(encoding="utf-8"))
    registered = {entry["slug"] for entry in entries}
    existing = [
        slug for slug in SLUGS
        if slug in registered or (ROOT / "stories" / slug / "index.html").exists()
    ]
    if existing:
        parser.error("Already present or partially generated: " + ", ".join(existing)
                     + ". Inspect the existing files before retrying; nothing has been changed.")

    files = [ROOT / "content" / "drafts" / f"{slug}.md" for slug in reversed(SLUGS)]
    # Validate every source and its registry links before the first write.
    for path in files:
        run("add_article.py", path, "--dry-run")
    if args.dry_run:
        print("Batch 1 preflight passed; no pages generated.")
        return

    # Refreshing a bulk-edit snapshot would discard unsaved edits to it.
    # Refuse to do so if it has changes relative to the checked-out revision.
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
    print("Batch 1 generated and article tests passed. Review the diff before committing.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, subprocess.CalledProcessError) as exc:
        sys.exit(f"Batch 1 stopped: {exc}. Inspect the working tree before retrying.")
