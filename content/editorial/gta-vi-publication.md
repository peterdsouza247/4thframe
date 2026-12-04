# The Anatomy of GTA VI — publication handoff

42 revised essays in seven parts. The series hub is generated at `series/gta-vi/`. The batch publisher stages all pages and the registry together, so mutual related-story links work. Existing articles are not re-rendered from stale drafts. The website integration PR should contain generated HTML, homepage, index, sitemap, registry, bulk editing snapshot and series hub before merge.

On the PR branch, run `python scripts/publish_gta_collection.py` and native rendering, review and exchange tests; `python scripts/test_gta_series.py` checks discovery and metadata. The existing validation workflow generates and commits files on pushes or manual dispatches of the dedicated publication branch. Review its result; if it does not trigger, run **Validate article content** manually on that branch, or run the commands locally and commit generated files. Do not merge an ungenerated PR.

**Before merging the book-production PR:** change Settings → Pages → Build and deployment → Source to **GitHub Actions**, and verify the website-only deployment. The allowlist stages public assets, stories, guides, reviews, search, books and series, plus the root index, robots, sitemap and search index. It excludes book-production, content, scripts and .github. A public repository is still public; this protects the deployed website, not GitHub source access.

External search engines: after merging and deploying, submit the existing sitemap URL in Search Console and Bing Webmaster Tools if connected. The internal search index is generated automatically. Search-engine crawling, indexing and rankings are not guaranteed.

Editorial caveat: the preceding fact-check report left 46 external references awaiting direct verification and 9 partial/restricted. Treat this PR as a draft pending author approval and source clearance. No publication date is asserted in metadata and no official Rockstar images are added.
