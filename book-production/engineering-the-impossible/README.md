# Engineering the Impossible: KDP production

Author: Peter Brendan. The complete production snapshot is in `editions/kdp/`.
It includes Kindle, paperback and case-laminate hardcover assets. The current
6 x 9 inch print interior is 220 pages. The approved front art is preserved;
the back uses the Leonida-inspired neon waterfront.

Build the current sources with `python book-production/kdp/run.py --book Engineering`.
Add `--snapshot` to refresh the tracked edition files after validation. The full
ZIP is written to `build/kdp/Engineering-the-Impossible-KDP-Production.zip` and
uploaded as the `kdp-Engineering` Actions artifact. See [the production guide](../kdp/README.md).

The former two-file editorial-proof builder is a compatibility entry point for
the production pipeline. Its conventional paperback and Kindle filenames are
retained for existing links. Historical review-copy instructions follow.

# Engineering the Impossible — book production

## Economical paper review copy

`build_review_copy.py` creates an A4, two-column, black-text proof credited to **Peter Brendan**. It uses 10-point body text and 8.5-point source notes, continuous chapters, and no cover image or forced blank pages. The full main text, 42 chapters, seven parts, six interludes, three tables and all 152 source-note definitions are retained. It omits the redundant front contents list and replaces the front matter with a compact review-copy heading. This is a reading proof, not the retail book layout.

Install Pandoc and Liberation Serif fonts, then:

    python -m pip install -r book-production/engineering-the-impossible/requirements-review.txt
    python book-production/engineering-the-impossible/build_review_copy.py

The current manuscript produces **48 A4 pages**, compared with the 219-page paperback proof. The [ready-to-print economical PDF](editions/engineering-the-impossible-economy-review.pdf) and its [count report](editions/engineering-the-impossible-economy-review.json) are committed alongside the retail proofs. Print one PDF page per A4 side at 100%/actual size, black and white. Duplex uses 24 sheets; per-side print charges may still apply. The builder also writes a validation/count report and sample page renders beside its output.

This directory is intentionally excluded from the website-only Pages artifact. The public website has a 42-essay collection and a series landing page, not a book download link.

**Important:** the GitHub repository itself is public; this directory is not confidential or access-controlled. Switch Settings → Pages → Build and deployment → Source to GitHub Actions, verify the website-only deployment and absence of book-production URLs, then merge this PR. Do not rely on robots.txt, noindex or an unlinked directory for access control.

## Editions

- `editions/engineering-the-impossible-paperback.pdf`: 6 × 9-inch, monochrome text interior, mirrored inner and outer margins, embedded serif fonts, page numbers, paginated contents, numbered chapters and source notes, no bleed.
- `editions/engineering-the-impossible-kindle.epub`: reflowable EPUB3, title/author/language metadata, linked hierarchical contents, linked notes, no fixed page numbers.

The full book includes its introduction, 42 chapters, seven parts, six book-only interludes and 152 distinct chapter-level source-note definitions. The reader-facing footnotes may repeat a source when cited more than once. No third-party artwork, ISBN, retail price or release date has been invented. These are production-formatted files; KDP preview, physical proof and final author review remain publication steps.

## Regenerate

Install Pandoc (with EPUB3 support), Liberation Serif fonts and WeasyPrint system libraries, then:

    python -m pip install -r book-production/engineering-the-impossible/requirements.txt
    python book-production/engineering-the-impossible/build_editions.py
    python scripts/stage_pages.py

The shared KDP workflow validates all three formats and uploads the complete ZIP; it never commits generated files automatically. The site staging step checks that neither file appears in its allowlisted artifact.

## Merge sequence

1. Review and merge the GTA VI website PR once editorial source clearance and CI are satisfactory.
2. Switch Pages to GitHub Actions and verify the deployed website-only artifact.
3. Retarget this stacked PR to main before merge, preserving the website branch ancestry (merge commit preferred). If squash merging the website PR, rebase or recreate this book branch from main to avoid replaying the website changes.
4. Verify that only book-production and its build workflow are in this PR diff. The site search index and sitemap should not change.
