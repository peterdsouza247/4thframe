# Long-form editorial programme — Batch 2

Five independent research-led essays in the approved 25-article programme (original ideas 5–9). Original idea 1 remains excluded. This branch is stacked on Batch 1 (PR #46); PR #47 targets the Batch 1 branch. Its own articles have no references to unregistered Batch 1 slugs. Publish Batch 1 first, then bring its latest commits into Batch 2 before generating Batch 2. Retain the predecessor branch until the dependent PR is retargeted to main.

## Editorial plan and evidence

| # | Essay | Distinct argument | Approx. prose words | Source notes |
|---:|---|---|---:|---:|
| 5 | Why Some Games Feel Like Coming Home | Familiar virtual places become meaningful through personal history, learned geography, persistent objects and social relationships. Nostalgia is not automatically avoidance. | 2641 | 3 |
| 6 | The Psychology of Loot: The Science of Wanting More | A reward should create meaningful play after acquisition; distinguish reward learning, earned items, crafting, collection and paid random purchases. | 2858 | 5 |
| 7 | Why We Keep Starting Games We Never Finish | Beginnings offer possibility; continuation requires sustained motivation and recoverable context. Finishing is not the only measure of a worthwhile experience. | 2795 | 6 |
| 8 | Escapism: When Is It Healthy? | Consider motives, flexibility and consequences rather than diagnosing from duration; distinguish recovery, avoidance and clinical impairment. | 2688 | 6 |
| 9 | Can a Video Game Make Us Better People? | Separate perspective-taking, affective empathy, action and transfer to everyday behaviour. Moral choices in fiction are not a character assessment. | 2921 | 6 |

Total: approximately 13,903 words excluding source-note definitions, 26 numbered source notes. Counts use whitespace-delimited tokens and include headings; publisher reading times may differ.

## Source assessment

- Nostalgia: Bowman and Wulf's review (2023); Wulf and colleagues' retro gaming paper (2018); Coulson et al.'s survey of 740 MMO players. Survey results are not generalised to every player or interpreted as a causal effect.
- Loot: Schultz (2016) on reward prediction error, Zendle and Cairns (2018, 2019), Spicer et al.'s systematic review, and Ryan et al. (2006). Avoid equating dopamine with pleasure, inferring causation from correlations or conflating paid boxes with earned drops. All probabilities in the essay are hypothetical.
- Unfinished games: Ryan et al., 2024 novelty study, two choice-overload meta-analyses (2010 and 2015), 2014 diary study, and achievement-based scope research. The 14% average completion figure is scoped to the historical 725-title sample, not the whole market. Applying consumer choice research to game libraries is explicitly interpretive.
- Escapism: Reinecke (2009), 2026 longitudinal study and systematic review, Ryan et al., Vuorre et al. (2022), WHO ICD-11 guidance. Distinguish correlational evidence from causation, average effects from individual cases and reflective questions from clinical screening. No personal diagnosis or treatment claims.
- Empathy: social cognition systematic review, official This War of Mine and Undertale descriptions, Greitemeyer and Mügge's meta-analysis, Kral et al.'s randomised trial (2018), and 2026 adult digital intervention meta-analysis. The Crystals of Kaydor trial's null between-group behavioural result is included; imaging findings are not represented as evidence of lasting moral improvement. The 2026 pooled estimate concerns diverse digital interventions, not ordinary gaming alone.

Research links were checked against accessible journal, institutional and official records during drafting. Some studies were appraised from abstracts rather than full text; this is editorial synthesis, not a systematic review. All claims about games are illustrative design analysis, not invented hands-on sessions. No personal recollections are attributed to the author without confirmation.

## Editorial review

- British/Indian spelling, section headings in sentence case, game titles in italics and numbered source notes.
- No invented personal memories, interviews, participant results or commercial-game measurements.
- No major plot revelations; no unlicensed imagery.
- Distinct scopes across five articles; avoid duplicating Batch 1 companion attachment, convenience and AI themes or the later optimisation article.
- Structural audit against main's 94-entry article registry: all five pass required metadata, unique slugs, unique tags, existing related targets, source reference/definition matching, contents markers, spoiler delimiter balance and target word count.
- Existing CSS cover classes are used. Original illustrations and diagrams are optional future enhancements; not included in this batch.

## Publication handoff

All articles live in content/drafts/ and use the standard ARTICLE-TEMPLATE.md metadata. Each has a deck, SEO description, homepage summary, category, topic tags, related links, CSS cover class, TOC and linked numbered notes. No publication date is assigned.

From a clean checkout of this branch, after the Batch 1 publication commit is included:

    python scripts/publish_long_form_batch_02.py --dry-run
    python scripts/publish_long_form_batch_02.py

The helper preflights all five new sources, checks for local unimported edits in the bulk Markdown snapshot, and invokes the existing publisher in reverse order so the new homepage cards appear in editorial order. It refreshes the bulk edit snapshot and runs the two native article test scripts. It will refuse an already or partially registered batch. If interrupted after writes begin, inspect the working tree before restarting; do not discard unrelated changes.

Direct cloning failed DNS resolution in the execution environment. The native Python publisher and regression tests, browser rendering, generated metadata and deployment checks have not been executed. Generated HTML, registry, search, homepage and sitemap changes are therefore not included in this draft PR. Review sources, prose and generated diff before merging; check for existing test failures independently. No changes to main or deployments were made.
