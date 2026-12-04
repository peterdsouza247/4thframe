# The Science of Play — editorial and discovery handoff

## Positioning

Working title: **The Science of Play**.

Working subtitle: **How Video Games Are Made, Why They Matter, and Why They Are So Difficult to Get Right**.

The audience overlaps with readers of Jason Schreier's *Blood, Sweat, and Pixels*, *Press Reset* and *Play Nice*, but the editorial proposition is distinct. Those works are grounded in extensive reporting and interviews. This book is analytical nonfiction: psychology, game design, software architecture and the conditions of production, illustrated through public accounts, research, documented independent-game development and hypothetical models. It must not claim access to private studio decisions or interviews that have not been conducted.

Other useful audience adjacencies include readers interested in game design, game feel, software architecture and the economics of creative work. The book is intended for technically curious players as well as developers, not solely for programmers. No claim of endorsement, association or comparable commercial success is made. The title and subtitle are working choices and require author approval and a title/market check before release.

## Proposed jacket / store description

Why can a video game work perfectly and still be no fun? Why do we care about characters who don't exist? Why does a game that looks continuous have to be assembled in pieces, and why can a team of talented developers spend years struggling to finish it?

*The Science of Play* explores the relationship between the people who make video games and the people who play them. Drawing on software engineering, public research, the work of commercial studios and the documented development of four independent games, Peter D’Souza examines the decisions that make games memorable — and the difficult work of keeping those decisions coherent.

From the timing of a sword strike to the psychology of loot, the architecture of a living world to the economics of a blockbuster, twenty-five chapters explain why making a game that works is only the beginning. For curious players, aspiring developers and anyone who has wondered what lies behind the screen.

## Developmental edition

The twenty-five original essays have been reordered into four narrative parts. Each has a new chapter title, a bespoke closing transition and targeted edition-specific copy changes. These are applied to the sources at assembly, rather than modifying the web originals. The new opening, part openings, three interludes and conclusion connect the experience of players to design, implementation and production. Seven monochrome explanatory illustrations supplement the existing fifteen diagrams. The latter remain in their original style until a print design pass.

The book builder checks the expected 25 slugs, exact copy-edit anchors, source-note consistency, spoiler syntax and diagram existence, and assembles a Markdown edition with an explicit contents list, chapter-numbered endnotes, printed spoiler warnings and local SVGs. It does not produce a typeset print-ready PDF or an EPUB. Some original essays still need a full sentence-level edit and a dedicated technical fact-check; do not call this a final commercial manuscript. Confirm personal recollections and first-person introduction passages with the author. Recheck dated market figures, legal developments and citation URLs; external links are not verified by the assembly script.

## Automatic SEO and discoverability

The book metadata lives in book.json. The existing site builder invokes build_book_discovery.py, which generates a single crawlable landing page once all 25 companion essays are registered and present. The page uses descriptive title, description, canonical URL, OG and Twitter tags, WebPage/Book structured data, actual live article titles, relevant topic phrases, a homepage navigation link, reciprocal companion-essay links, a site-search row and a sitemap entry. It does not serve the compiled book or claim availability, publication date, price, ISBN, reviews or ratings. The full manuscript build is separate. The repository itself is public and book source material is visible there; if exclusivity or unpublished-manuscript privacy matters, move the book sources to a private repository before submission.

Search terms are editorially selected for relevance, not asserted to have verified search volume or ranking potential. Avoid meta-keywords tags and keyword stuffing. Search engines may generate different titles/snippets or choose not to index the page; structured data does not guarantee rich results. The search focus phrases are a starting point, not a ranking forecast.

| Reader intent | Useful query themes | Companion material |
|---|---|---|
| Behind the scenes of game development | how video games are made; why making games is hard | AI-assisted development, production trap, finished game |
| Game development industry | AAA game budgets; indie game production; game release culture | production, release, ownership |
| Psychology of games | why games are fun; attachment to video game characters; gaming nostalgia | reasons we play |
| Game design | combat design; player agency; loot systems; game pacing | design chapters |
| Technical curiosity | why games stutter; how open worlds load; how save files work | engineering chapters |
| Mobile and accessibility | touchscreen game design; mobile game performance | mobile chapter |

For KDP, the seven metadata candidate phrases in book.json are intentionally descriptive and do not contain competitor names, other books' titles, rankings or marketing claims. Confirm category choices and keywords against actual KDP options and marketplace autocomplete when preparing the listing. They are not automatically submitted to any storefront. Use the working subtitle only if approved and consistent with the final title page and cover.

A useful future editorial acquisition channel is a genuinely researched reading guide to nonfiction about making video games, including Schreier's three books and other independently chosen relevant works. It should explain what each book covers and who would benefit from it, not masquerade as a review based on reading that has not occurred. Link the book only with an honest disclosure of authorship. Avoid competitor names in KDP keyword fields or implying affiliation.

Measure actual discovery after the companion page is live: set up Google Search Console, submit the sitemap, verify indexing, and review search impressions, clicks and queries over time. Revise descriptions and internal link text according to actual reader intent. No Search Console account is connected and no keyword-volume data has been measured.

Reference guidance:
- Google Search Central, [SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide), [Search Essentials](https://developers.google.com/search/docs/essentials), [people-first content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content).
- Amazon KDP, [Make Your Book More Discoverable with Keywords](https://kdp.amazon.com/en_US/help/topic/G201298500), [Metadata Guidelines](https://kdp.amazon.com/en_US/help/topic/G201097560).
- Hachette, [Press Reset](https://www.hachettebookgroup.com/titles/jason-schreier/press-reset/9781538735497/) and [Play Nice](https://www.hachettebookgroup.com/titles/jason-schreier/play-nice/9781538725429/).

## Build and integration

The book branch is stacked on Batch 5 (PR #50). Merge the source PRs #46–50 in order, preserving ancestry and retargeting each child, then merge this PR. PR #51 (publication automation) can be merged independently; it adds a separate workflow. Neither branch publishes directly to main. If the article sources have already been copy-edited, the book's exact-match edit anchors may need reapproval before assembly.

From a checkout:

    python scripts/build_book.py --check
    python scripts/build_book.py

Alternatively run **Build Science of Play manuscript** from Actions once the workflow and sources are on main. Download the resulting manuscript artifact (Markdown, SVGs and a build report); the job has read-only repository access. The .book-build directory is excluded from Git.

Run **Prepare publication PR** with programme mode after all source PRs merge. The book landing page will be built as part of the same site changes, and the resulting PR can be reviewed before publication. If the articles were already generated, choose rebuild mode. The existing web publishing workflow does not publish the compiled book.

The native Python build and end-to-end Actions execution were not run in the authoring environment because GitHub cannot be resolved by the local runtime. The source anchors were inspected via the GitHub connector; runner verification remains required. Complete a manuscript review, source verification and visual proof before commercial publication.
