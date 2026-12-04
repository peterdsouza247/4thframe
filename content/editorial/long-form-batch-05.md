# Long-form editorial programme — Batch 5: Engineering, Economics and Sustainability

Final five essays in the approved 25-article programme, excluding original idea 1. The branch extends Batch 4 (PR #49), which extends #48, #47 and #46 in that order.

## Editorial plan and evidence

| Original # | Article | Distinct argument | Approx. words | Source notes |
|---:|---|---|---:|---:|
| 18 | The Hidden Complexity of a Save Game | Persist semantic state, not live object references; preserve consistency, durability, identity and version compatibility. | 3132 | 4 |
| 19 | The Technology Behind Seamless Worlds | Streaming is a staged process with memory, time, dependency and activation constraints; continuity is a design choice. | 3240 | 6 |
| 29 | The AAA Production Trap: The Case for Smaller Games | Match scope to the creative and financial purpose; avoid equating scale with quality or small teams with guaranteed success. | 2906 | 6 |
| 31 | The Death of the Finished Game | Distinguish a complete promised experience from an immutable build; use quality evidence rather than the calendar alone to establish readiness. | 3197 | 6 |
| 32 | Why Mobile Gaming Deserves Better | Design around direct touch, physical devices, interruptions, sustainable performance and understandable commercial arrangements. | 2945 | 8 |

Batch total: approximately 15,420 whitespace-delimited prose words (including headings and excluding source-note definitions), 30 numbered source notes, 48 sections and five original SVG explanatory diagrams.

## Research and review

- Save games: Godot and Unreal saving documentation, SQLite atomic commit and corruption guidance, Steam Cloud conflict support. Distinguish atomic replacement from durable storage, checksums from validation or authentication, and synchronisation from backup. Illustrative architecture does not imply proprietary source access. Platform-specific storage guarantees require implementation-specific verification.
- Seamless worlds: Epic level streaming, World Partition and HLOD documentation; Godot background loading and thread-safe APIs; Insomniac's public streaming and Spider-Man postmortem summaries and Rift Apart rendering/I/O session description; Nixxes' July 2023 PC feature announcement. The 20 m/s and two-second example is hypothetical, not a benchmark. Separate render readiness from gameplay readiness and shader compilation from streaming.
- AAA production: reporting on the 2023 FTC litigation's development-cost disclosures; LocalThunk's 2024 interview, Team Cherry's 2017 release announcement, Sandfall Interactive's 2026 interview, the November 2026 GDC survey preview, Valve's Steam visibility documentation. Reported development costs are not total spending or representative averages. The $2m/$100m comparison assumes $25 retained per copy and is arithmetic, not financial forecasting. Survey data describes respondents, not the entire industry. Avoid survivor bias, simplistic budget comparisons and conflating a core team's headcount with everyone who contributed.
- Finished games: Supergiant's Hades FAQ and full-release announcement, CD Projekt's October 2020 delay statement and January 2021 account of the launch, Hello Games' release log and September 2026 update statement, GDC survey announcements. Distinguish openly advertised Early Access from an advertised full release; do not claim knowledge of undisclosed internal decisions. QA, refactoring and release gates are proposed practices rather than claims about the private process of a named studio.
- Mobile: Sensor Tower's February 2026 estimates for 2025, Apple game controls and design guidance, Android lifecycle and power/thermal documentation, developer and publisher descriptions of Slice & Dice, Vampire Survivors, Florence and Monument Valley. The $82bn figure is estimated mobile in-app purchase revenue, not all mobile gaming revenue or the earnings of a typical game. Mobile FAQ describes launch monetisation; recheck current details before publication.

Sources are linked in the article endnotes. Conference material was assessed from available session descriptions rather than complete recordings; market estimates, platform requirements and current commercial claims should be rechecked at publication. Numerical examples, state models and diagrams are original illustrative material, not empirical data. No new firsthand playtesting or private implementation knowledge is claimed.

All five articles use British/Indian English, the existing Markdown metadata conventions, a contents marker, related-story links, existing CSS cover styles and numbered source notes. Their five SVGs have accessible descriptions, image alt text and visible credit. Provenance is recorded in IMAGE-RIGHTS.md. No third-party screenshots, additional cover art or publication dates are included.

## Programme-level audit

| Batch | Scope | Essays | Approx. words | Numbered source notes | Original diagrams |
|---:|---|---:|---:|---:|---:|
| 1 | Flagship essays | 5 | 13,512 | 24 | 0 |
| 2 | The psychology of play | 5 | 13,903 | 26 | 0 |
| 3 | Under the Hood | 5 | 14,664 | 21 | 5 |
| 4 | Player and designer | 5 | 14,976 | 18 | 5 |
| 5 | Engineering, economics and sustainability | 5 | 15,420 | 30 | 5 |
| Total | | 25 | 72,475 | 119 | 15 |

All 25 Markdown drafts were fetched again from the final stacked branch. Checked that their slugs do not already exist in the 94-entry live registry, their related links refer to existing articles or earlier batches (no forward dependencies), and numbered source references have matching definitions. All passed these checks. Batch 5 additionally passed its required metadata, unique tags, contents marker, spoiler delimiter, word-count and embedded SVG existence/description checks. The total counts are approximate and include headings; reading times may differ.

These checks establish source-level consistency only. Direct Git access failed DNS resolution, so native publisher execution, full regression tests, external link revalidation and visual browser review remain outstanding. No generated article HTML, registry, homepage, search index, sitemap or bulk editing snapshot updates were made. No changes were made directly to main.

## Stacked publication handoff

Publish and merge in sequence, beginning with PR #46. On each batch branch, run the native batch publishing helper only after incorporating the final publication commits of its predecessor. Inspect the generated diff, test and commit it before merging. Prefer merge commits to preserve ancestry; retain each predecessor branch until the dependent PR has been retargeted to main. If squash merging is required, explicitly rebase or rebuild the dependent branch and verify its diff.

Once the first four batches are published and their twenty registered article pages are present on Batch 5's branch:

    python scripts/publish_long_form_batch_05.py --dry-run
    python scripts/publish_long_form_batch_05.py

The helper verifies the twenty predecessor registry entries and HTML files, refuses duplicate or partial publication, protects uncommitted bulk-editor changes, delegates to the existing publisher, refreshes the bulk editing snapshot and invokes native article tests. It does not commit or deploy. If an invocation stops after writing, inspect the working tree before retrying and do not discard unrelated work.

After the final merge, the article registry should contain 119 entries if the starting 94 entries have not changed. Verify that all 25 new pages are present, discoverable through homepage and search, linked correctly, and represented in the sitemap and bulk editing export. Test mobile and desktop article rendering and review source links before public release.

The writing programme is complete at the draft level. The manuscript could support a nonfiction collection after separate book-level editing, source review, transitions and removal of web-specific navigation. It is not yet a finished book or a published website update.
