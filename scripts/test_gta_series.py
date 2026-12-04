#!/usr/bin/env python3
"""Verify the public collection's metadata, source anchors and discovery."""
from html import unescape
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
BASE="https://peterdsouza247.github.io/4thframe/"
REL="series/gta-vi/"
NS="http://www.sitemaps.org/schemas/sitemap/0.9"
def main():
    config=json.loads((ROOT/"content/gta-vi-series.json").read_text())
    chapters=[c for p in config["parts"] for c in p["articles"]]
    assert len(config["parts"])==7 and all(len(p["articles"])==6 for p in config["parts"])
    slugs=[c["slug"] for c in chapters]
    assert len(set(slugs))==42
    registered=json.loads((ROOT/"content/articles.json").read_text())
    index=json.loads((ROOT/"search-index.json").read_text())
    urls=[r["url"] for r in index]
    assert len(urls)==len(set(urls))
    by_url={r["url"]:r for r in index}
    locs=[n.text for n in ET.parse(ROOT/"sitemap.xml").getroot().iter(f"{{{NS}}}loc")]
    assert len(locs)==len(set(locs))
    home=(ROOT/"index.html").read_text()
    from editorial_visibility import hidden_slugs, landing_hidden
    hidden=hidden_slugs(ROOT)
    hidden_hub=landing_hidden(REL,ROOT)
    if hidden_hub:
        assert not (ROOT/REL/"index.html").exists()
        assert REL not in home and BASE+REL not in locs and REL not in by_url
    else:
        hub=(ROOT/REL/"index.html").read_text()
        assert REL in home and BASE+REL in locs and REL in by_url
    titles,descs=set(),set()
    for c in chapters:
        slug=c["slug"]; url=f"stories/{slug}/"
        if slug in hidden:
            assert not any(e["slug"]==slug for e in registered)
            assert url not in home and url not in by_url and BASE+url not in locs
            assert not (ROOT/url/"index.html").exists()
            continue
        assert sum(e["slug"]==slug for e in registered)==1
        assert url in home and BASE+url in locs
        if not hidden_hub:
            assert "../../"+url in hub
        page=(ROOT/url/"index.html").read_text()
        assert f'<link rel="canonical" href="{BASE+url}">' in page
        assert f'<meta property="og:url" content="{BASE+url}">' in page
        assert '<meta name="twitter:title"' in page
        assert ("../../"+REL in page) == (not hidden_hub)
        title=unescape(re.search(r"<h1[^>]*>(.*?)</h1>",page,re.S)[1])
        desc=unescape(re.search(r'<meta name="description" content="([^"]+)"',page)[1])
        assert title not in titles and desc not in descs
        titles.add(title); descs.add(desc)
        article=json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>',page,re.S)[1])
        assert article["@type"]=="Article" and article["mainEntityOfPage"]==BASE+url and article["headline"]==title
        row=by_url[url]
        assert row["title"]==title and row["description"]==desc and "GTA VI" in row["tags"] and len(row["body"])>1000
        assert "[^" not in row["body"], slug
        anchors=set(re.findall(r'\bid="([^"]+)"',page))
        assert all(a in anchors for a in re.findall(r'href="#(source-(?:ref|note)-[^"]+)"',page)),slug
    assert not any("book-production/" in x for x in urls+locs)
    print("GTA VI: public pages, landing visibility, metadata, source anchors and search records verified.")
if __name__=="__main__":
    main()
