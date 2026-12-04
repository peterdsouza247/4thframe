#!/usr/bin/env python3
"""Register the mutually linked GTA VI collection in one generation pass."""
import itertools
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from add_article import parse_markdown, render_body, article_html, homepage_card, update_readme, BASE
from prepare_publication import protect_bulk_edits, verify_outputs

ROOT = Path(__file__).resolve().parents[1]
NS = "http://www.sitemaps.org/schemas/sitemap/0.9"

def run(script, *args):
    subprocess.run([sys.executable, str(ROOT / "scripts" / script), *args], cwd=ROOT, check=True)

def main():
    protect_bulk_edits()
    config = json.loads((ROOT / "content/gta-vi-series.json").read_text())
    chapters = [c for p in config["parts"] for c in p["articles"]]
    all_slugs = [c["slug"] for c in chapters]
    assert len(all_slugs) == len(set(all_slugs)) == 42
    from editorial_visibility import hidden_slugs
    hidden = hidden_slugs(ROOT)
    chapters = [c for c in chapters if c["slug"] not in hidden]
    slugs = [c["slug"] for c in chapters]
    registry_path = ROOT / "content/articles.json"
    entries = json.loads(registry_path.read_text())
    registered = {x["slug"] for x in entries}
    present = set(slugs) & registered
    if present and present != set(slugs):
        raise ValueError("Partially registered GTA VI collection; inspect before retrying.")
    if present:
        assert all((ROOT / "stories" / s / "index.html").is_file() for s in slugs)
        run("build_content.py")
        run("test_gta_series.py")
        return
    plans = []
    allowed = registered | set(slugs)
    for chapter in chapters:
        slug = chapter["slug"]
        source = ROOT / "content/drafts" / (slug + ".md")
        target = ROOT / "stories" / slug / "index.html"
        if target.exists():
            raise ValueError("Unregistered existing page: " + slug)
        meta, body = parse_markdown(source.read_text(encoding="utf-8"))
        assert meta["slug"] == slug and meta["title"] == chapter["title"]
        related = [s for s in meta.get("related", []) if s not in hidden]
        meta["related"] = related
        assert slug not in related and len(related) == len(set(related)) and set(related) <= allowed
        markup = render_body(body)
        for image in re.findall(r'<img src="([^"]+)"', markup):
            assert (target.parent / image).resolve().is_file(), image
        prose = re.sub(r"^\[\^\d+\]: .+$", "", body, flags=re.M)
        prose = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", prose)
        minutes = max(1, round(len(re.findall(r"\b[\w’'-]+\b", prose)) / 220))
        plans.append((source, target, meta, article_html(meta, markup, minutes), homepage_card(meta, minutes)))
    home_path = ROOT / "index.html"
    home = home_path.read_text()
    marker = '    <div class="stories">\n'
    assert marker in home
    home = home.replace(marker, marker + "".join(x[4] for x in plans), 1)
    start = home.index(marker)
    end = home.index("    </div>\n  </section>", start)
    numbers = itertools.count(2)
    home = home[:start] + re.sub(r'(<span class="art-label">[^<]+ / )\d+(</span>)',
        lambda m: m[1] + f"{next(numbers):02d}" + m[2], home[start:end]) + home[end:]
    sitemap_path = ROOT / "sitemap.xml"
    ET.register_namespace("", NS)
    sitemap = ET.parse(sitemap_path)
    locs = {x.text for x in sitemap.getroot().iter(f"{{{NS}}}loc")}
    for source, target, meta, html, _ in plans:
        entry = dict(slug=meta["slug"], type=meta["type"], tags=meta["tags"], related=meta.get("related", []))
        if meta.get("published"):
            entry["published"] = meta["published"]
        entries.append(entry)
        url = BASE + "stories/" + meta["slug"] + "/"
        assert url not in locs
        node = ET.SubElement(sitemap.getroot(), f"{{{NS}}}url")
        ET.SubElement(node, f"{{{NS}}}loc").text = url
        if meta.get("published"):
            ET.SubElement(node, f"{{{NS}}}lastmod").text = meta["published"]
    readme = ROOT / "README.md"
    readme_text = update_readme(readme.read_text(), entries)
    for _, target, _, html, _ in plans:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(html, encoding="utf-8")
    home_path.write_text(home, encoding="utf-8")
    registry_path.write_text(json.dumps(entries, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    readme.write_text(readme_text, encoding="utf-8")
    sitemap.write(sitemap_path, encoding="unicode", xml_declaration=True)
    run("build_content.py")
    run("export_articles.py", "--overwrite")
    verify_outputs([x[0] for x in plans])
    run("test_gta_series.py")
    print("Generated public essays, registry, homepage, search, sitemap and editorial snapshot.")

if __name__ == "__main__":
    main()
