#!/usr/bin/env python3
"""Test book discovery page generation against a temporary static-site fixture."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import xml.etree.ElementTree as ET

import build_book_discovery as discovery


class BookDiscovery(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        patcher = patch.object(discovery, "ROOT", self.root)
        patcher.start()
        self.addCleanup(patcher.stop)
        (self.root / "content/book").mkdir(parents=True)
        self.relative = "books/the-science-of-play/"
        book = dict(title="The Science of Play", subtitle="How games are made", author="Author",
                    description="A book about game design", web=dict(path=self.relative,
                    title="Game design | The Science of Play", description="A book in development",
                    tags=["Game design"]), parts=[dict(title="Part I", chapters=[
                        dict(slug="example", title="Example", focus="Game design")])])
        self.write_json("content/book/book.json", book)
        self.write_json("content/articles.json", [])
        self.write_json("search-index.json", [])
        (self.root / "index.html").write_text('<nav><a href="search/">Search</a></nav>', encoding="utf-8")
        (self.root / "sitemap.xml").write_text(
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"></urlset>',
            encoding="utf-8")

    def write_json(self, path, value):
        (self.root / path).write_text(json.dumps(value), encoding="utf-8")

    def test_defer_until_companions_exist(self):
        discovery.main()
        self.assertFalse((self.root / self.relative / "index.html").exists())
        self.assertEqual(json.loads((self.root / "search-index.json").read_text()), [])

    def test_generated_page_is_idempotent_and_linked(self):
        self.write_json("content/articles.json", [dict(slug="example")])
        page = self.root / "stories/example/index.html"
        page.parent.mkdir(parents=True)
        page.write_text('<h1>Current &amp; accurate title</h1><!-- topics:start -->'
                        '<aside class="related-stories" aria-label="Related stories"><ul></ul></aside>'
                        '<!-- topics:end -->', encoding="utf-8")
        discovery.main()
        paths = [page, self.root / "index.html", self.root / self.relative / "index.html",
                 self.root / "search-index.json", self.root / "sitemap.xml"]
        before = [p.read_bytes() for p in paths]
        discovery.main()
        self.assertEqual(before, [p.read_bytes() for p in paths])
        self.assertEqual(page.read_text().count("Explore The Science of Play"), 1)
        html = paths[2].read_text()
        self.assertIn("Current &amp; accurate title", html)
        self.assertIn('href="../../stories/example/"', html)
        self.assertIn('rel="canonical"', html)
        self.assertIn('"@type": "Book"', html)
        self.assertEqual(len(json.loads(paths[3].read_text())), 1)
        self.assertEqual(len(list(ET.parse(paths[4]).getroot())), 1)
        self.write_json("content/articles.json", [])
        with self.assertRaisesRegex(ValueError, "missing companion essays"):
            discovery.main()

    def test_optional_further_reading_is_linked_only_when_live(self):
        config = self.root / "content/book/book.json"
        book = json.loads(config.read_text())
        book["further_reading"] = [
            dict(slug="optional", focus="Production"),
            dict(slug="unpublished", focus="History"),
        ]
        self.write_json("content/book/book.json", book)
        self.write_json("content/articles.json", [dict(slug="example")])
        template = ('<h1>Article</h1><!-- topics:start -->'
                    '<aside class="related-stories" aria-label="Related stories"><ul></ul></aside>'
                    '<!-- topics:end -->')
        for slug in ("example", "optional"):
            page = self.root / "stories" / slug / "index.html"
            page.parent.mkdir(parents=True)
            page.write_text(template, encoding="utf-8")
        discovery.main()
        hub = self.root / self.relative / "index.html"
        self.assertNotIn("Behind the Games", hub.read_text())
        self.write_json("content/articles.json", [dict(slug="example"), dict(slug="optional")])
        discovery.main()
        self.assertIn('href="../../stories/optional/"', hub.read_text())
        self.assertNotIn('href="../../stories/unpublished/"', hub.read_text())
        optional = self.root / "stories/optional/index.html"
        self.assertEqual(optional.read_text().count("Explore The Science of Play"), 1)
        before = hub.read_bytes(), optional.read_bytes()
        discovery.main()
        self.assertEqual(before, (hub.read_bytes(), optional.read_bytes()))


if __name__ == "__main__":
    unittest.main()
