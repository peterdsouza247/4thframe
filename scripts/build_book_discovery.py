#!/usr/bin/env python3
"""Build a crawlable book discovery page from editorial metadata and live articles.

No full manuscript is served; do not announce a release date, price, ISBN or
retail availability until those facts are supplied and verified.
"""
from html import escape
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://peterdsouza247.github.io/4thframe/"
NS = "http://www.sitemaps.org/schemas/sitemap/0.9"
START, END = "<!-- science-of-play:start -->", "<!-- science-of-play:end -->"


def main():
    book = json.loads((ROOT / "content/book/book.json").read_text(encoding="utf-8"))
    web = book["web"]
    relative = web["path"]
    from editorial_visibility import landing_hidden
    if landing_hidden(relative, ROOT):
        return
    canonical = BASE + relative
    entries = json.loads((ROOT / "content/articles.json").read_text(encoding="utf-8"))
    live = {entry["slug"] for entry in entries}
    planned = [chapter for part in book["parts"] for chapter in part["chapters"]]
    # The book's discovery page becomes visible only when all its companion essays
    # exist; the publishing action calls build_content after each new article.
    if not all(ch["slug"] in live and (ROOT / "stories" / ch["slug"] / "index.html").is_file()
               for ch in planned):
        if (ROOT / relative / "index.html").exists():
            raise ValueError("Existing book page has missing companion essays; review before rebuilding.")
        print("Book discovery page deferred until all 25 companion essays are published.")
        return
    # Further reading is optional and may be published incrementally.
    further = [ch for ch in book.get("further_reading", [])
               if ch["slug"] in live and (ROOT / "stories" / ch["slug"] / "index.html").is_file()]
    linked = planned + further
    titles = {}
    for ch in linked:
        page = (ROOT / "stories" / ch["slug"] / "index.html").read_text(encoding="utf-8")
        match = re.search(r"<h1[^>]*>(.*?)</h1>", page, flags=re.S)
        if not match:
            raise ValueError("Missing chapter companion H1: " + ch["slug"])
        from html import unescape
        titles[ch["slug"]] = unescape(re.sub(r"<[^>]+>", "", match[1]))
    h = lambda value: escape(value, quote=True)
    sections = []
    for part in book["parts"]:
        links = "".join(f'<li><a href="../../stories/{h(ch["slug"])}/">{h(titles[ch["slug"]])}</a>'
                        f' — {h(ch["focus"])}</li>' for ch in part["chapters"])
        sections.append(f'<section><h2>{h(part["title"])}</h2><ol>{links}</ol></section>')
    if further:
        links = "".join(f'<li><a href="../../stories/{h(ch["slug"])}/">{h(titles[ch["slug"]])}</a>'
                        f' — {h(ch["focus"])}</li>' for ch in further)
        sections.append('<section><h2>Behind the Games: further reading</h2><p>Independent reading guides and articles on the people and practice of game development.</p><ul>' + links + '</ul></section>')
    schema = {"@context": "https://schema.org", "@type": "WebPage", "name": web["title"],
              "url": canonical, "description": web["description"], "inLanguage": "en",
              "mainEntity": {"@type": "Book", "name": book["title"],
                             "alternateName": book["subtitle"],
                             "description": book["description"], "inLanguage": "en",
                             "author": {"@type": "Person", "name": book["author"],
                                        "url": BASE + "#about"},
                             "genre": "Nonfiction", "about": web["tags"]}}
    structured = json.dumps(schema, ensure_ascii=False).replace("<", "\\u003c")
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{h(web["title"])}</title>
<meta name="description" content="{h(web["description"])}">
<link rel="canonical" href="{h(canonical)}">
<meta property="og:type" content="website">
<meta property="og:title" content="{h(web["title"])}">
<meta property="og:description" content="{h(web["description"])}">
<meta property="og:url" content="{h(canonical)}">
<meta property="og:site_name" content="Fourth Frame">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{h(web["title"])}">
<meta name="twitter:description" content="{h(web["description"])}">
<link rel="icon" href="../../assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="../../assets/style.css">
<script type="application/ld+json">{structured}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="mast"><div class="shell"><div class="mast-row"><a class="wordmark" href="../../">Fourth<i>.</i>Frame</a></div>
<nav class="nav" aria-label="Sections"><a href="../../#long-reads">Long reads</a><a href="../../guides/">Guides</a><a href="../../search/">Search</a><a href="../../#about">About</a></nav></div></header>
<main id="main" class="shell">
<header class="article-header"><span class="kicker">Nonfiction book in development</span><h1>{h(book["title"])}</h1><p class="article-deck">{h(book["subtitle"])}</p><p>By {h(book["author"])}</p></header>
<article class="article-body">
<p>{h(book["description"])}</p>
<p>For curious players, software engineers, independent developers and readers interested in the people and processes behind games. The book combines public research and technical case studies with documented independent-development experience. It is analytical nonfiction, not an account based on undisclosed studio interviews.</p>
<h2>Explore the companion essays</h2>
<p>Read the original web essays by subject below. The separate book edition brings them together with a new introduction, transitions, illustrations and conclusion. The manuscript is still in development; no publication date or purchase link is being announced.</p>
{"".join(sections)}
<p><a href="../../#about">About the author and Fourth Frame</a></p>
</article></main>
</body></html>
'''
    target = ROOT / relative / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(html, encoding="utf-8")
    homepage = ROOT / "index.html"
    home = homepage.read_text(encoding="utf-8")
    home = re.sub(re.escape(START) + r".*?" + re.escape(END), "", home, flags=re.S)
    marker = '<a href="search/">Search</a>'
    if marker not in home:
        raise ValueError("Homepage search navigation marker missing")
    home = home.replace(marker, START + f'<a href="{h(relative)}">Book</a>' + END + marker, 1)
    homepage.write_text(home, encoding="utf-8")
    # Reciprocal crawlable link in the builder-owned related-stories section.
    link = f'<li><a href="../../{h(relative)}">Explore The Science of Play</a></li>'
    for ch in linked:
        page = ROOT / "stories" / ch["slug"] / "index.html"
        markup = page.read_text(encoding="utf-8")
        marker = r'(<!-- topics:start -->.*?<aside class="related-stories" aria-label="Related stories">.*?</ul>)(</aside>.*?<!-- topics:end -->)'
        def add_link(match):
            return match[1].replace(link, "").removesuffix("</ul>") + link + "</ul>" + match[2]
        updated, count = re.subn(marker, add_link, markup, count=1, flags=re.S)
        if count != 1:
            raise ValueError("Missing owned related-story block: " + ch["slug"])
        if updated != markup:
            page.write_text(updated, encoding="utf-8")

    search_path = ROOT / "search-index.json"
    rows = json.loads(search_path.read_text(encoding="utf-8"))
    rows = [row for row in rows if row["url"] != relative]
    rows.append(dict(title=book["title"] + ": " + book["subtitle"], url=relative,
                     type="Long read", description=web["description"], tags=web["tags"],
                     body=book["description"] + " " + " ".join(ch["focus"] for ch in linked)))
    search_path.write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    ET.register_namespace("", NS)
    sitemap_path = ROOT / "sitemap.xml"
    sitemap = ET.parse(sitemap_path)
    urls = {node.text for node in sitemap.getroot().iter(f"{{{NS}}}loc")}
    if canonical not in urls:
        ET.SubElement(ET.SubElement(sitemap.getroot(), f"{{{NS}}}url"), f"{{{NS}}}loc").text = canonical
        sitemap.write(sitemap_path, encoding="utf-8", xml_declaration=True)
    print("Updated book discovery page, homepage link, search and sitemap.")


if __name__ == "__main__":
    main()
