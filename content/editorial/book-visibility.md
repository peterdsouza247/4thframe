# Editorial visibility

The selected 21 GTA VI and 12 Science of Play chapters are reserved for their respective books. Both landing pages are hidden. All other chapters and the six companion essays remain public. The single source of truth is content/editorial-visibility.json; do not publish an exclusive chapter using add_article.py or prepare_publication.py. To apply a changed policy, first preserve or import any edits in the bulk editor, then run:

    python scripts/apply_editorial_visibility.py
    python scripts/test_editorial_visibility.py
    python scripts/test_gta_series.py
    python scripts/stage_pages.py

The migration deletes generated public routes, trims the registry, homepage cards, related links and sitemap, regenerates search and the editable snapshot, and archives affected registry records for review. It preserves all 67 chapter Markdown sources and both book manifests. The GTA book PDF/EPUB and build scripts from merged PR #61 are restored on main's ancestry. Public GitHub Pages must deploy via the website-only Actions workflow, never the repository root. The stage step fails closed if a hidden route, sitemap/search entry or link remains. A public GitHub repository exposes source files and history regardless of website settings. Previously indexed pages may remain cached; request temporary removals in Search Console if needed. Do not add robots.txt disallow rules for removed URLs: crawlers need to observe their 404 responses.

To reintroduce a reserved article, remove its slug from the policy after editorial approval, then use the native publisher. Original registry metadata is preserved in withdrawn-article-registry.json. To reintroduce a landing page, explicitly change its landing_visibility; the existing builders may also require all chapters to be public, so revise them if creating a sample-only landing page.

CI should commit the generated files to this PR branch. Do not merge until all checks pass and the actual generated removals are present.
