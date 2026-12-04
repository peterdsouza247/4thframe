#!/usr/bin/env python3
"""Withdraw selected pages without touching book chapter sources; safe to rerun."""
import json
from pathlib import Path
import subprocess
import sys
import xml.etree.ElementTree as ET

from add_article import update_readme
from prepare_publication import protect_bulk_edits
from editorial_visibility import ROOT, hidden_slugs, hidden_paths, forbidden, scrub_public_links, verify_public_tree

NS = "http://www.sitemaps.org/schemas/sitemap/0.9"

def write_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

def main():
    protect_bulk_edits()
    hidden = hidden_slugs()
    reg = ROOT / "content/articles.json"
    entries = json.loads(reg.read_text(encoding="utf-8"))
    archive = ROOT / "content/editorial/withdrawn-article-registry.json"
    saved = json.loads(archive.read_text()) if archive.exists() else {}
    # Preserve original metadata and related lists for future deliberate republication.
    for entry in entries:
        if entry["slug"] in hidden or hidden.intersection(entry["related"]):
            saved.setdefault(entry["slug"], entry.copy())
    write_json(archive, saved)
    public = [{**e, "related": [s for s in e["related"] if s not in hidden]}
              for e in entries if e["slug"] not in hidden]
    assert all((ROOT / "content/drafts" / (s + ".md")).is_file() for s in hidden)
    write_json(reg, public)
    for relative in hidden_paths():
        folder = ROOT / relative
        if folder.exists():
            # Routes consist of generated index.html only; refuse unexpected assets.
            unexpected = [p for p in folder.iterdir() if p.name != "index.html"]
            if unexpected:
                raise ValueError(f"Unexpected files in withdrawn route {relative}: {unexpected}")
            (folder / "index.html").unlink(missing_ok=True)
            folder.rmdir()
    sitemap = ROOT / "sitemap.xml"
    ET.register_namespace("", NS)
    xml = ET.parse(sitemap)
    for node in list(xml.getroot()):
        loc = node.find(f"{{{NS}}}loc")
        if loc is not None and forbidden(loc.text):
            xml.getroot().remove(node)
    xml.write(sitemap, encoding="unicode", xml_declaration=True)
    readme = ROOT / "README.md"
    readme.write_text(update_readme(readme.read_text(), public), encoding="utf-8")
    scrub_public_links()
    subprocess.run([sys.executable, str(ROOT / "scripts/build_content.py")], check=True, cwd=ROOT)
    subprocess.run([sys.executable, str(ROOT / "scripts/export_articles.py"), "--overwrite"], check=True, cwd=ROOT)
    verify_public_tree(ROOT)
    print(f"Withdrew {len(hidden)} articles; {len(public)} public registry entries remain.")

if __name__ == "__main__":
    main()
