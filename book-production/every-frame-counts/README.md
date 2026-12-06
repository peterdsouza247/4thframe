# Every Frame Counts: writing pack

Working material for Peter Brendan's **Not Pulling Punches** and **The Illusion of Speed**, assembled 6 December 2026.

The two books should be fun and informative for curious gamers, with additional technical depth. Personal preferences give the narrator a point of view; evidence determines technical and historical conclusions. Follow the repository's [editorial voice guide](../../EDITORIAL-VOICE.md) alongside the book-specific direction below.

## Start here

| File | Purpose and current status |
|---|---|
| [Book plans](Every-Frame-Counts-Book-Plans.md) | Both sixteen-chapter outlines, agreed editorial direction, grouped writing sequence, research leads and unresolved questions. |
| [Chapter briefs](Every-Frame-Counts-Chapter-Briefs.md) | All 32 briefs, each with an opening situation, central question, evidence, technical explanation, possible figure and reader takeaway. |
| [Reference notes and style guide](Every-Frame-Counts-Reference-Style-Guide.md) | Five supplied videos and a provisional interpretation of their relevance. Access limits are explicit; descriptions and chapter markers are not a full audiovisual review. |
| [Author questionnaire](Every-Frame-Counts-Author-Questionnaire.md) | Updated Q01–Q63, confirmed context, five recorded links and focused follow-ups. Editable [Word copy](Every-Frame-Counts-Author-Questionnaire.docx). No answers have been invented. |
| [Just Out of Reach](Just-Out-of-Reach.md) | Fighting F5 sample, awaiting revision with confirmed personal material and further evidence. |
| [Permission to Crash](Permission-to-Crash.md) | Racing R12 sample, awaiting revision with confirmed memories and further evidence. |

The briefs and both samples also have Word copies in this directory. Markdown is the editable source; update it before regenerating a Word review copy. Keep the original figures in `figures/` beside the sample sources so image links continue to work.

## Continue drafting

1. Peter can answer in the Word questionnaire or in chat using question IDs. Start with Q56–Q59 while the references are fresh, or use the suggested first batch in the questionnaire. Record only answers he actually supplies, keeping uncertainty and background-only boundaries intact.
2. Use the answers to refine the style guide and the two samples. Existing sample prose is a review draft, not evidence that a proposed gameplay test has been carried out.
3. Develop F5–F7 together, with F8 as the bridge; develop R5, R6 and R8 together, supported by R4 and R7. Follow the remaining groups in the plan. F and R are chapter identifiers within the fighting and racing books respectively.
4. Track research claims with a source and locator, date or game version, evidence category, verification status and the chapter they support. Distinguish developer intention, released behaviour, player discovery, explanatory models and personal recollection.
5. Verify the gameplay examples and test the fighting exercise before publication. The overhead racer is unconfirmed; the Ridge Racer documentary and precise viewpoint claim remain unresolved. Do not assume playing a game alone establishes readiness for a real race.

The latest book plan and reference guide carry editorial refinements made after the original brief dossier and samples. Apply those refinements when revising the existing briefs; retain their six required fields and avoid silently treating a proposed example as verified.

## Rebuild review copies manually

The checked-in Word files are ready to read; rebuilding is optional. With Python and the packages in `tools/requirements.txt`, run from this directory:

```bash
python -m pip install -r tools/requirements.txt
python tools/build_review_pack.py
python tools/build_author_questionnaire.py
```

The first script redraws both original figures and rebuilds the chapter-brief dossier and sample Word files. The second rebuilds the questionnaire. Each explicitly overwrites its review copies from Markdown. Do not type answers only into a Word file and then regenerate over them; incorporate authorised answers into the working source first or retain the answered copy separately.

These tools have portable paths. No workflow or scheduled build has been added, and these books are not yet configured as complete KDP manuscripts.

## Website publication boundary

This directory is under `book-production/`, which the existing website staging allowlist excludes. Nothing here is registered as an article, added to site navigation or included in site search or the sitemap. The repository is public, so source files and PRs are visible on GitHub. Website exclusion does not make the files confidential. Keep any future private questionnaire answers outside this public pack.

Validate the existing publication boundary from the repository root with:

```bash
python scripts/test_editorial_visibility.py
python scripts/stage_pages.py
```

Site publication and complete manuscript production require their own later work. This pack prepares drafting without publishing new book content on the website.
