#!/usr/bin/env python3
"""Regression checks for the selected chapters and fail-closed deployment."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from editorial_visibility import ROOT, policy, hidden_slugs, hidden_paths, forbidden, require_public, remove_hidden_links, verify_public_tree
from prepare_publication import plan

class Visibility(unittest.TestCase):
    def test_selected_chapters_preserved_and_removed(self):
        data = policy(ROOT)["collections"]
        gta = data["engineering-the-impossible"]["book_exclusive"]
        science = data["the-science-of-play"]["book_exclusive"]
        self.assertEqual((len(gta),len(science),len(hidden_slugs())),(21,12,33))
        series = json.loads((ROOT/"content/gta-vi-series.json").read_text())
        book = json.loads((ROOT/"content/book/book.json").read_text())
        gs = {c["slug"] for p in series["parts"] for c in p["articles"]}
        bs = {c["slug"] for p in book["parts"] for c in p["chapters"]}
        self.assertEqual((len(gs),len(bs)),(42,25))
        self.assertEqual(len(gs-set(gta)),21)
        self.assertEqual(len(bs-set(science)),13)
        self.assertTrue(set(gta)<=gs and set(science)<=bs)
        for s in gs|bs:
            self.assertTrue((ROOT/"content/drafts"/(s+".md")).is_file(),s)
        entries = json.loads((ROOT/"content/articles.json").read_text())
        slugs={e["slug"] for e in entries}
        self.assertFalse(slugs & hidden_slugs())
        self.assertTrue((gs|bs)-hidden_slugs() <= slugs)
        self.assertTrue(all(not hidden_slugs().intersection(e["related"]) for e in entries))
        self.assertTrue(all(c["slug"] in slugs for c in book["further_reading"]))
        verify_public_tree(ROOT)
        for path in ("manuscript.md","editions/engineering-the-impossible-paperback.pdf","editions/engineering-the-impossible-kindle.epub"):
            self.assertTrue((ROOT/"book-production/engineering-the-impossible"/path).is_file(),path)

    def test_explicit_publication_is_rejected(self):
        for slug in sorted(hidden_slugs()):
            with self.assertRaisesRegex(ValueError,"reserved"):
                require_public(slug)
            with self.assertRaisesRegex(ValueError,"reserved"):
                plan(slug,set())
        self.assertEqual(len(hidden_paths()),35)

    def test_link_removal_preserves_prose(self):
        s=sorted(hidden_slugs())[0]
        url="../../stories/"+s+"/"
        markup=f'<p>See <a href="{url}"><em>this essay</em></a> for context.</p><ul><li><a href="{url}">Hidden</a></li><li><a href="../../stories/public/">Visible</a></li></ul>'
        result=remove_hidden_links(markup,"stories/example/index.html")
        self.assertIn("See <em>this essay</em> for context.",result)
        self.assertIn("Visible",result)
        self.assertNotIn(url,result)
        self.assertTrue(forbidden("/4thframe/stories/"+s+"/index.html?x=1"))
        self.assertFalse(forbidden("https://example.com/stories/"+s+"/"))

    def test_stale_page_fails_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            site=Path(tmp)
            path=site/next(iter(hidden_paths()))
            path.mkdir(parents=True)
            with self.assertRaisesRegex(ValueError,"Hidden route"):
                verify_public_tree(site)

if __name__=="__main__":
    unittest.main()
