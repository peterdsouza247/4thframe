#!/usr/bin/env python3
"""Regenerate the public series hub, reciprocal links, search row and sitemap."""
from html import escape, unescape
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://peterdsouza247.github.io/4thframe/"
REL = "series/gta-vi/"
NS = "http://www.sitemaps.org/schemas/sitemap/0.9"
START, END = "<!-- gta-series:start -->", "<!-- gta-series:end -->"

def main():
    from editorial_visibility import landing_hidden
    if landing_hidden(REL, ROOT):
        return
    config = json.loads((ROOT / "content/gta-vi-series.json").read_text())
    chapters = [c for p in config["parts"] for c in p["articles"]]
    entries = json.loads((ROOT / "content/articles.json").read_text())
    live = {e["slug"] for e in entries}
    target = ROOT / REL / "index.html"
    if not all(c["slug"] in live for c in chapters):
        if target.exists():
            raise ValueError("Existing GTA VI hub has missing registered essays.")
        return
    # Published page metadata is authoritative after a later editorial edit.
    for c in chapters:
        page = (ROOT / "stories" / c["slug"] / "index.html").read_text()
        c["title"] = unescape(re.search(r"<h1[^>]*>(.*?)</h1>", page, re.S)[1])
        c["description"] = unescape(re.search(r'<meta name="description" content="([^"]+)"', page)[1])
    h = lambda x: escape(x, quote=True)
    canonical = BASE + REL
    title = config["title"] + " | Fourth Frame"
    desc = config["description"]
    sections = []
    for i, part in enumerate(config["parts"], 1):
        items = "".join('<li><a href="../../stories/' + h(c["slug"]) + '/">' + h(c["title"]) + '</a><p>' + h(c["description"]) + '</p></li>' for c in part["articles"])
        sections.append(f'<section><h2>Part {i}: {h(part["title"])}</h2><ol start="{(i-1)*6+1}">{items}</ol></section>')
    schema = {"@context":"https://schema.org","@type":"CollectionPage","name":config["title"],"description":desc,"url":canonical,"inLanguage":"en","mainEntity":{"@type":"ItemList","numberOfItems":42,"itemListElement":[{"@type":"ListItem","position":i,"url":BASE+"stories/"+c["slug"]+"/","name":c["title"]} for i,c in enumerate(chapters,1)]}}
    structured = json.dumps(schema,ensure_ascii=False).replace("<","\\u003c")
    html = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{h(title)}</title><meta name="description" content="{h(desc)}"><link rel="canonical" href="{canonical}">
<meta property="og:type" content="website"><meta property="og:title" content="{h(config['title'])}"><meta property="og:description" content="{h(desc)}"><meta property="og:url" content="{canonical}">
<meta property="og:site_name" content="Fourth Frame"><meta name="twitter:card" content="summary"><meta name="twitter:title" content="{h(config['title'])}"><meta name="twitter:description" content="{h(desc)}">
<link rel="icon" href="../../assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="../../assets/style.css">
<script type="application/ld+json">{structured}</script><script defer src="../../assets/analytics.js"></script>
</head><body><a class="skip" href="#main">Skip to content</a><header class="mast"><div class="shell"><div class="mast-row"><a class="wordmark" href="../../">Fourth<i>.</i>Frame</a></div><nav class="nav" aria-label="Sections"><a href="../../#long-reads">Long reads</a><a href="../../guides/">Guides</a><a href="../../search/">Search</a><a href="../../#about">About</a></nav></div></header>
<main id="main" class="shell"><header class="article-header"><span class="kicker">Fourth Frame special series</span><h1>{h(config['title'])}</h1><p class="article-deck">Engineering, storytelling and the extraordinary complexity of building a virtual world.</p><p>By Peter D’Souza</p></header>
<article class="article-body"><p>{h(desc)}</p><p>Read the essays in order or choose the subjects that interest you. This independent editorial series is not affiliated with or endorsed by Rockstar Games or Take-Two Interactive. Technical interpretations draw on public sources and established engineering principles, not confidential studio information.</p>
{"".join(sections)}<p><a href="../../search/?tag=GTA%20VI">Search GTA VI essays</a></p></article></main><footer class="footer shell"><span>Fourth Frame</span><a href="#main">Back to top ↑</a></footer></body></html>
"""
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(html, encoding="utf-8")
    home_path = ROOT / "index.html"
    home = home_path.read_text()
    home = re.sub(re.escape(START)+r".*?"+re.escape(END),"",home,flags=re.S)
    marker = '<a href="search/">Search</a>'
    assert marker in home
    home_path.write_text(home.replace(marker,START+'<a href="'+REL+'">GTA VI</a>'+END+marker,1),encoding="utf-8")
    link = '<li><a href="../../'+REL+'">Explore The Anatomy of GTA VI</a></li>'
    for c in chapters:
        page = ROOT / "stories" / c["slug"] / "index.html"
        markup = page.read_text()
        pattern = r'(<!-- topics:start -->.*?<aside class="related-stories" aria-label="Related stories">.*?)(</ul></aside>.*?<!-- topics:end -->)'
        updated,count = re.subn(pattern,lambda m:m[1].replace(link,"")+link+m[2],markup,count=1,flags=re.S)
        assert count==1,c["slug"]
        page.write_text(updated,encoding="utf-8")
    search_path = ROOT / "search-index.json"
    rows = json.loads(search_path.read_text())
    rows = [r for r in rows if r["url"] != REL]
    rows.append(dict(title=config["title"],url=REL,type="Long read",description=desc,tags=["GTA VI","Rockstar Games","Game development"],body=desc+" "+" ".join(c["title"]+" "+c["description"] for c in chapters)))
    search_path.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    ET.register_namespace("",NS)
    sitemap_path = ROOT / "sitemap.xml"
    sitemap = ET.parse(sitemap_path)
    if canonical not in {n.text for n in sitemap.getroot().iter(f"{{{NS}}}loc")}:
        ET.SubElement(ET.SubElement(sitemap.getroot(),f"{{{NS}}}url"),f"{{{NS}}}loc").text=canonical
        sitemap.write(sitemap_path,encoding="unicode",xml_declaration=True)
    print("Updated GTA VI series discovery, internal links, search and sitemap.")

if __name__ == "__main__":
    main()
