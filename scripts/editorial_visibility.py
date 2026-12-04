#!/usr/bin/env python3
"""One publication policy; book sources are deliberately independent of web visibility."""
from html import unescape
import json
from pathlib import Path
import posixpath
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://peterdsouza247.github.io/4thframe/"
POLICY = "content/editorial-visibility.json"

def policy(root=ROOT):
    path = root / POLICY
    if not path.exists():
        return {"collections": {}, "drafts": []}
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("version") != 1 or data.get("default_article_visibility") != "public":
        raise ValueError("Invalid editorial visibility policy")
    groups = data["collections"]
    slugs = [s for c in groups.values() for s in c["book_exclusive"]] + data.get("drafts", [])
    if len(slugs) != len(set(slugs)) or not all(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", s) for s in slugs):
        raise ValueError("Duplicate or invalid hidden slugs")
    for c in groups.values():
        if c["landing_visibility"] not in ("public", "draft") or not re.fullmatch(r"(?:books|series)/[a-z0-9-]+/", c["landing_path"]):
            raise ValueError("Invalid landing visibility or path")
    return data

def hidden_slugs(root=ROOT):
    data = policy(root)
    return set(data.get("drafts", [])) | {s for c in data["collections"].values() for s in c["book_exclusive"]}

def hidden_paths(root=ROOT):
    return {f"stories/{s}/" for s in hidden_slugs(root)} | {
        c["landing_path"] for c in policy(root)["collections"].values() if c["landing_visibility"] != "public"}

def landing_hidden(path, root=ROOT):
    return path in hidden_paths(root)

def require_public(slug, root=ROOT):
    if slug in hidden_slugs(root):
        raise ValueError(f"{slug}: reserved for a book or unpublished draft; change editorial visibility first")

def canonical_relative(url, page="index.html"):
    parsed = urlsplit(unescape(url))
    if parsed.netloc and parsed.netloc.lower() != "peterdsouza247.github.io":
        return None
    if parsed.scheme and not parsed.netloc:
        return None
    path = unquote(parsed.path)
    if not path:
        return None
    if parsed.netloc or path.startswith("/"):
        if not path.startswith("/4thframe/"):
            return None
        path = path.removeprefix("/4thframe/")
    else:
        path = posixpath.join(posixpath.dirname(page), path)
    path = posixpath.normpath(path).removesuffix("/index.html").rstrip("/")
    return path + "/"

def forbidden(url, page="index.html", root=ROOT):
    relative = canonical_relative(url, page)
    return relative is not None and any(relative == prefix or relative.startswith(prefix) for prefix in hidden_paths(root))

ANCHOR = re.compile(r'<a\b[^>]*\bhref=(["\'])(.*?)\1[^>]*>(.*?)</a>', re.I | re.S)
HREF = re.compile(r'\bhref=(["\'])(.*?)\1', re.I | re.S)
BLOCK = re.compile(r'<article\b[^>]*>.*?</article>', re.I | re.S)
LI = re.compile(r'<li\b[^>]*>\s*(<a\b[^>]*>.*?</a>)\s*</li>', re.I | re.S)

def remove_hidden_links(markup, page, root=ROOT, homepage=False):
    # Drop complete cards and pure discovery list entries; keep prose labels intact.
    if homepage:
        markup = BLOCK.sub(lambda m: "" if any(forbidden(a[2], page, root) for a in HREF.finditer(m[0])) else m[0], markup)
    for name in ("science-of-play", "gta-series"):
        marker = re.compile(r"<!-- "+name+r":start -->.*?<!-- "+name+r":end -->", re.S)
        markup = marker.sub(lambda m: "" if any(forbidden(a[2],page,root) for a in HREF.finditer(m[0])) else m[0], markup)
    markup = LI.sub(lambda m: "" if (a := ANCHOR.fullmatch(m[1])) and forbidden(a[2], page, root) else m[0], markup)
    markup = ANCHOR.sub(lambda m: m[3] if forbidden(m[2], page, root) else m[0], markup)
    if homepage:
        markup = re.sub(r"(?m)^[ \t]+$", "", markup)
        # Close gaps in long-read card numbering after withdrawing cards.
        from itertools import count
        counter = count(2)
        start = markup.find('    <div class="stories">')
        end = markup.find("    </div>\n  </section>", start)
        if start >= 0 and end >= 0:
            markup = markup[:start] + re.sub(r'(<span class="art-label">[^<]+ / )\d+(</span>)', lambda m: m[1] + f"{next(counter):02d}" + m[2], markup[start:end]) + markup[end:]
    return markup

def scrub_public_links(root=ROOT):
    candidates = [root / "index.html"]
    for folder in ("stories", "guides", "reviews", "search", "books", "series"):
        candidates.extend((root / folder).rglob("*.html"))
    for path in candidates:
        relative = path.relative_to(root).as_posix()
        if forbidden("/4thframe/" + relative, root=root):
            continue
        before = path.read_text(encoding="utf-8")
        after = remove_hidden_links(before, relative, root, homepage=relative == "index.html")
        if after != before:
            path.write_text(after, encoding="utf-8")

def verify_public_tree(site, root=ROOT):
    import xml.etree.ElementTree as ET
    paths = hidden_paths(root)
    for relative in paths:
        if (site / relative).exists():
            raise ValueError("Hidden route present: " + relative)
    rows = json.loads((site / "search-index.json").read_text(encoding="utf-8"))
    for row in rows:
        if forbidden(row["url"], root=root):
            raise ValueError("Hidden search entry: " + row["url"])
    for loc in ET.parse(site / "sitemap.xml").getroot().iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc"):
        if forbidden(loc.text, root=root):
            raise ValueError("Hidden sitemap entry: " + loc.text)
    for page in site.rglob("*.html"):
        # When checking repository rather than staged artifact, limit to website paths.
        relative = page.relative_to(site).as_posix()
        if relative != "index.html" and relative.split("/")[0] not in {"stories","guides","reviews","search","books","series","assets"}:
            continue
        for a in HREF.finditer(page.read_text(encoding="utf-8")):
            if forbidden(a[2], relative, root):
                raise ValueError(f"Hidden link in {relative}: {a[2]}")
