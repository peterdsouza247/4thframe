# Long-form editorial programme — Batch 4: The Relationship Between Player and Designer

Five original design essays in the approved 25-article programme. Original idea 1 remains excluded. The branch extends PR #48; PR #48 extends #47, which extends #46.

## Editorial plan and evidence

| Original # | Article | Distinct editorial argument | Approx. words | Source notes |
|---:|---|---|---:|---:|
| 10 | When the Optimal Way to Play Is the Least Fun | Rational strategies can undermine a game's intended experience when incentives do not support its interesting activities. Optimisation itself remains legitimate play. | 2864 | 3 |
| 20 | The Art of Making Players Feel Powerful Without Making Them Powerful | Coherent feedback and opportunities to exercise abilities can communicate strength without changing damage or removing challenge. | 2943 | 3 |
| 22 | The Beauty of Being Lost: The Death of Discovery | Curiosity depends on intelligible evidence and meaningful uncertainty, not merely the absence of instructions. | 3040 | 4 |
| 24 | The Illusion of Choice: The Paradox of Player Freedom | Distinguish instrumental, expressive and narrative agency; allow convergence without erasing consequences or exaggerating promises. | 3025 | 3 |
| 25 | The Art of Wasting the Player's Time | Distinguish practice, chosen routine, travel and reflection from administrative delay and padding. Duration is not itself evidence of value or waste. | 3104 | 5 |

Total: approximately 14,976 words excluding numbered source definitions, 18 source notes, 48 sections and five original SVG diagrams.

## Research and review

- Optimisation: Soren Johnson's June 2011 design commentary on exploits, the 2025 Scientific Reports study of learning progress, difficulty and enjoyment, and Ryan, Rigby and Przybylski's work on game motivation. Examples from Skyrim, Pokémon, Sifu and Hades are interpretive analysis, not new playtesting or universal claims about optimal builds.
- Perceived power: the IEEE survey of game feel, the 2020 action-RPG study of audiovisual embellishment (3,018 participants), and id Software's 2018 GDC presentation on push-forward combat in DOOM. The study is not treated as a universal formula for feedback intensity. Damage values and illustrations are hypothetical. Keep cosmetic reactions separate from gameplay interruption.
- Discovery: Association for Psychological Science's explanation of Loewenstein's information-gap account, Nintendo's 2017 GDC session, Kelsey Beachum's GDC session on Outer Wilds and Microsoft's accessibility guidance. Curiosity-driven exploration is not equated with deliberately inadequate guidance. No significant plot revelations from Outer Wilds.
- Agency: research comparing Disco Elysium and Astroneer, Fendt et al.'s 2012 text-based narrative study, and BioWare's official 2012 Extended Cut announcements. A non-significant difference is not proof of equivalence; do not extrapolate a particular text experiment to every narrative game. The Mass Effect 3 discussion is in a collapsed spoiler block.
- Time: the 2025 learning-progress study, self-determination theory, Kojima's 2019 interview, the Death Stranding developer AMA and the 2022 article interpreting grinding as rhetorical repetition. The latter is not presented as a causal study of enjoyment. Session timings are illustrative. The article concerns pacing and repetition, not the excluded live-service homework idea.

Source links were located in publisher, academic, institutional and conference records. Some sources were reviewed via abstracts or session descriptions rather than full texts or recordings. The articles distinguish sourced evidence, examples and original editorial proposals. No invented firsthand play, private source-code access or measured performance results are attributed to the author.

## Diagrams and editorial standards

One original SVG per essay, each with a title, description, viewBox, alt text and visible credit. IMAGE-RIGHTS.md records provenance. Existing CSS cover styles are retained; no new cover assets, third-party screenshots or publication dates are included. British/Indian spelling, contents markers, numbered source notes and SEO metadata follow the existing publishing format. Related links target the current registry or earlier batches only, so reverse-order publication within this batch introduces no forward dependency.

## Verification

All five drafts passed structural checks against the 94 currently registered articles plus the 15 preceding drafts: required metadata, unique slugs/tags, valid related targets, matched reference definitions, contents markers, balanced spoiler delimiters, 2,600–4,000-word targets and accessible SVG paths. These are source-level checks, not execution of the native publisher, automated site tests or visual browser validation.

Direct Git access was tested with git ls-remote and failed because github.com could not be resolved. Native generation and regression tests have not been run. The draft PR does not yet contain generated article HTML, registry, homepage cards, search index, sitemap or bulk editing snapshot changes.

## Stacked publication procedure

Complete each parent batch and bring its latest publication commits into the child branch before generating that child. Prefer ancestry-preserving merges and retain predecessor branches until dependents are retargeted. If squash merging is required, rebuild/rebase the dependent branch and verify its diff against main.

After Batches 1–3 are generated and their 15 articles are registered on the Batch 4 branch:

    python scripts/publish_long_form_batch_04.py --dry-run
    python scripts/publish_long_form_batch_04.py

The helper delegates to the existing native publisher, verifies all 15 predecessor pages and registry entries, refuses partial or repeated publication, protects uncommitted bulk-editor changes, inserts cards in reverse editorial order, refreshes the bulk editor and runs the existing rendering and exchange tests. It does not commit or deploy. Review output, correct any issues and commit generated changes before merging. If an invocation stops after writes begin, inspect the working tree and do not discard unrelated changes.

Batch 5 should start from the latest Batch 4 branch while this PR is open, or from main if the entire stack has already merged.
