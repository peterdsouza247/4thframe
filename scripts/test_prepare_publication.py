#!/usr/bin/env python3
"""Regression tests for publication planning and bulk-editor safeguards."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import prepare_publication as publication
from export_articles import edit_digest


class PublicationPlan(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        patcher = patch.object(publication, "ROOT", self.root)
        patcher.start()
        self.addCleanup(patcher.stop)
        (self.root / "content/drafts").mkdir(parents=True)

    def draft(self, slug, related=(), body="A paragraph."):
        meta = dict(title=slug, slug=slug, type="Long read", description="Description",
                    summary="Summary", category="Games", tags=["Games"], related=list(related))
        path = self.root / "content/drafts" / (slug + ".md")
        header = "\n".join(key + ": " + json.dumps(value) for key, value in meta.items())
        path.write_text("---\n" + header + "\n---\n\n" + body + "\n", encoding="utf-8")
        return path

    def page(self, slug):
        path = self.root / "stories" / slug / "index.html"
        path.parent.mkdir(parents=True)
        path.write_text("Existing live text", encoding="utf-8")
        return path

    def test_rebuild_does_not_select_drafts(self):
        self.draft("unapproved")
        self.assertEqual(publication.plan("rebuild", set()), [])

    def test_dependencies_override_reverse_card_order(self):
        first = self.draft("first")
        second = self.draft("second", ["first"])
        self.assertEqual(publication.plan("first,second", set()), [first, second])

    def test_independent_cards_reverse_order(self):
        first = self.draft("first")
        second = self.draft("second")
        self.assertEqual(publication.plan("first,second", set()), [second, first])

    def test_existing_html_is_preserved(self):
        page = self.page("live")
        self.draft("live", body="Old draft")
        self.assertEqual(publication.plan("live", {"live"}), [])
        self.assertEqual(page.read_text(), "Existing live text")

    def test_invalid_selections_fail(self):
        self.draft("first", ["second"])
        self.draft("second", ["first"])
        for selection in ("first,second", "first", "missing", "first,first", "../escape"):
            with self.subTest(selection=selection), self.assertRaises(ValueError):
                publication.plan(selection, set())

    def test_inconsistent_registry_fails(self):
        self.page("orphan")
        with self.assertRaises(ValueError):
            publication.plan("orphan", set())
        with self.assertRaises(ValueError):
            publication.plan("missing", {"missing"})

    def test_missing_image_fails(self):
        self.draft("image", body='![Illustration](../../assets/images/missing.svg "Original")')
        with self.assertRaises(ValueError):
            publication.plan("image", set())

    def test_bulk_edits_are_protected_even_when_committed(self):
        snapshot = self.root / "content/articles-edit.md"
        snapshot.write_text("placeholder", encoding="utf-8")
        fields = dict(title="Title", description="Description", summary="Summary", deck="")
        marker = dict(edit_sha256=edit_digest(fields, "Original."))
        entry = dict(fields=fields, body="Original.", marker=marker)
        with patch.object(publication, "read_bundle", return_value={"article": entry}):
            publication.protect_bulk_edits()
            entry["body"] = "Unimported changes."
            with self.assertRaisesRegex(ValueError, "Unimported bulk-editor changes"):
                publication.protect_bulk_edits()


if __name__ == "__main__":
    unittest.main()
