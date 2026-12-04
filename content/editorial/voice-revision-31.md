# Fourth Frame — 31-article voice revision

Single main-based PR. The approved 25 essays and six Behind the Games articles have been edited in place, with their existing slugs, titles, SEO fields, categories, tags, diagrams and research structure preserved. Revised prose is approximately 77,753 whitespace-delimited words excluding source-note definitions. All 31 receive rewritten openings and endings, bespoke sentence/paragraph revisions in the body, followed by a second consistency pass. This is a substantive editorial revision, not a new interview-based work or a fresh fact-check of every historical claim.

## Editorial choices

- Replaced recurring abstract openers, repetitive transitions and overly formal explanations with concrete gaming moments, more direct language, varied rhythm and restrained humour.
- Used the author's confirmed preferences and existing observations, especially the Elden Ring review, Mass Effect and Halo preferences, professional engineering and leadership experience, and documented independent-game design notes. No new interviews or reported playtest measurements were invented. First-person judgements remain subject to the author's approval.
- The general AI-and-fun essay retains its legitimate topic, research about AI tools, licensing and disclosure, but no longer presents the four named games as case studies. Its examples are explicitly hypothetical platforming, racing, city-building and cooperative-puzzle prototypes. Its four game-adjacent related links are replaced with general production/design articles. The former source note pointing to the four-game design journal is removed and the remaining notes renumbered. All other numbered research references are retained.
- Scanned the published search index for all registered articles and inspected raw published pages for the 21 articles mentioning the named games or four-game development. The association was in the AI-and-fun essay. Ordinary procedural generation and in-game AI references are not claims of generative production. Do not remove genuine attribution, licensing records or platform disclosures, or claim exclusively human production without evidence.
- Updated the book's 25 chapter edit keys and 14 book-specific anchors so they match the revised article copy. The separate book retains its introduction, interludes, illustrations and conclusion. Updated the editorial guide to support this voice in future work.

## Validation and publication

Source-level audit: all 31 drafts present and edited; 150 numbered source notes, matching references, valid registered related links, contents markers and balanced spoiler blocks. The AI essay body no longer names any of the four games. Titles and URL slugs remain stable. Native validation is required.

The **Validate and generate editorial voice revision** pull-request workflow checks out this specific same-repository branch, validates that main and the branch head have not advanced, runs scripts/apply_voice_revision.py (which uses the native import/export pipeline), runs native tests and book assembly validation, then commits generated output to the same PR branch only if the checks pass. There is no second PR and no automatic merge. Before merging, verify that the generated commit and its validation logs are present. If GitHub permissions prevent the branch update, check out the PR branch and run:

    python scripts/apply_voice_revision.py
    python scripts/test_article_rendering.py
    python scripts/test_article_exchange.py
    python scripts/test_reviews.py
    python scripts/test_book_discovery.py
    python scripts/build_book.py --check
    git diff --check

Review and commit the generated files to this branch. The script protects unimported bulk changes, refuses to replace live copy that differs from the original reviewed source, and verifies that unrelated article bodies and SEO/header fields are preserved. Do not run the ordinary new-article publisher on this revision: the articles already exist, and its explicit slug selector deliberately skips registered pages.

The authoring runtime could not clone GitHub (DNS failure). Native execution and end-to-end browser review are not claimed here; the Actions workflow is the intended generation and test path. Recheck first-person passages and external source links before commercial manuscript publication.

## Subsequent reconciliation

PR #59 (`editorial/author-voice-and-copyedit`) contains a separate, independently generated revision of these same 31 articles. Its article drafts, rendered pages, bulk snapshot, related links and chapter-specific edit anchors are treated as one matched set in the merge reconciliation, while the editorial guide and book metadata changes from this revision are retained. The book search entry follows the retained book metadata. The original branch-restricted script and workflow above are historical; do not rerun them against the reconciled copy. Normal article validation and manuscript assembly should verify the merged result.
