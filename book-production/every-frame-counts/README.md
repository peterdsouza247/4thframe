# Every Frame Counts: writing pack

Working material for Peter Brendan's **Not Pulling Punches** and **The Illusion of Speed**, assembled 6 December 2026.

The two books should be fun and informative for curious gamers, with additional technical depth. Personal preferences give the narrator a point of view; evidence determines technical and historical conclusions. Follow the repository's [editorial voice guide](../../EDITORIAL-VOICE.md) alongside the book-specific direction below.

## Current manuscript batch

The manuscripts now include four drafting batches: twelve chapters and about 28,600 words including notes. [Manuscript progress](Manuscript-Progress.md) records their scope and research limits. Read the [fighting manuscript](Every-Frame-Counts-Not-Pulling-Punches-Manuscript.md) or [racing manuscript](Every-Frame-Counts-The-Illusion-of-Speed-Manuscript.md); both also have Word review copies. These are partial manuscripts, not complete books.

The latest chapters are [I Pressed the Button](I-Pressed-the-Button.md), [The Punch Has Two Shapes](The-Punch-Has-Two-Shapes.md) and [The Car in the Living Room](The-Car-in-the-Living-Room.md). They supply the earlier input, contact and device-mapping explanations used by the existing tactical and vehicle-dynamics chapters.

## Start here

| File | Purpose and current status |
|---|---|
| [Editorial decisions](Every-Frame-Counts-Editorial-Decisions.md) | Current direction from the completed questionnaire; no private answers or autobiographical details. |
| [Book plans](Every-Frame-Counts-Book-Plans.md) | Both sixteen-chapter outlines, agreed editorial direction, grouped writing sequence, research leads and unresolved questions. |
| [Chapter briefs](Every-Frame-Counts-Chapter-Briefs.md) | All 32 briefs, each with an opening situation, central question, evidence, technical explanation, possible figure and reader takeaway. |
| [Reference notes and style guide](Every-Frame-Counts-Reference-Style-Guide.md) | Five supplied videos and a provisional interpretation of their relevance. Access limits are explicit; descriptions and chapter markers are not a full audiovisual review. |
| [Author questionnaire](Every-Frame-Counts-Author-Questionnaire.md) | Updated Q01–Q63, confirmed context, five recorded links and focused follow-ups. Editable [Word copy](Every-Frame-Counts-Author-Questionnaire.docx). No answers have been invented. |
| [Just Out of Reach](Just-Out-of-Reach.md) | Fighting F5, revised for the first manuscript batch, without assigned exercises or personal stories. |
| [Permission to Crash](Permission-to-Crash.md) | Racing R12, revised for the first manuscript batch, without autobiographical scenes. |

The original brief dossier and both samples also have Word copies in this directory. Batches two through four update eight relevant briefs in Markdown; the original brief-dossier Word file remains the earlier planning snapshot. The two compiled manuscript Word files are the current reading copies. Markdown is the editable source; update it before regenerating a Word review copy. Keep the original figures in `figures/` beside the sample sources so image links continue to work.

## Continue drafting

1. The completed questionnaire is a private working reference outside this repository. The pack retains its unanswered template. Follow the editorial decisions, updated plan and style guide; keep personal stories as background and identities anonymised. Blank answers do not block drafting.
2. The first batch applies the updated direction to F5 and R12 and adds F6 and R5. Batch two adds F7, R6 and R8. Batch three adds F8 and R7. Batch four adds F3-F4 and R4, developing commands, contact and the control interface. Continue with the character studies F1-F2 and the opening speed/viewpoint group, keeping unresolved historical claims provisional. The claims ledger distinguishes sourced material, explanatory models and outstanding gameplay verification.
3. Develop F5–F7 together, with F8 as the bridge; develop R5, R6 and R8 together, supported by R4 and R7. Follow the remaining groups in the plan. F and R are chapter identifiers within the fighting and racing books respectively.
4. Track research claims with a source and locator, date or game version, evidence category, verification status and the chapter they support. Distinguish developer intention, released behaviour, player discovery, explanatory models and personal recollection.
5. Verify the gameplay examples before publication. Explain practical consequences through narrated exchanges; no assigned exercise or practice log is required. The overhead racer is unconfirmed; the Ridge Racer documentary and precise viewpoint claim remain unresolved. Do not assume playing a game alone establishes readiness for a real race.

The editorial decisions, latest book plan and reference guide carry refinements made after the original brief dossier and samples. The F5 and R12 revisions now apply that direction. The remaining brief dossier should be updated alongside subsequent chapter drafts. Apply those refinements when revising the existing briefs; retain their six required fields and avoid silently treating a proposed example as verified.

## Rebuild review copies manually

The checked-in Word files are ready to read; rebuilding is optional. With Python and the packages in `tools/requirements.txt`, run from this directory:

```bash
python -m pip install -r tools/requirements.txt
python tools/build_review_pack.py
python tools/build_author_questionnaire.py
python tools/build_connected_figures.py
python tools/build_road_figure.py
python tools/build_input_figures.py
python tools/build_manuscripts.py
```

The review-pack script redraws both original figures and rebuilds the chapter-brief dossier and sample Word files. The questionnaire script rebuilds its unanswered template. The connected-figures script draws the three original batch-two diagrams. The road-figure script draws the original batch-three path sketch. The input-figures script draws the batch-four punch-region schematic and steering-response graph. The manuscript script assembles the current batches from the individual chapter Markdown files and rebuilds both manuscript Word files and the two revised sample copies. Each explicitly overwrites its review copies from Markdown. Do not type answers only into a Word file and then regenerate over them; keep the answered copy outside this public pack. Only non-personal editorial decisions should flow into public planning files.

These tools have portable paths. No workflow or scheduled build has been added, and these books are not yet configured as complete KDP manuscripts.

## Website publication boundary

This directory is under `book-production/`, which the existing website staging allowlist excludes. Nothing here is registered as an article, added to site navigation or included in site search or the sitemap. The repository is public, so source files and PRs are visible on GitHub. Website exclusion does not make the files confidential. Keep any future private questionnaire answers outside this public pack.

Validate the existing publication boundary from the repository root with:

```bash
python scripts/test_editorial_visibility.py
python scripts/stage_pages.py
```

Site publication and complete manuscript production require their own later work. This pack prepares drafting without publishing new book content on the website.


