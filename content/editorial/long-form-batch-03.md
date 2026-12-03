# Long-form editorial programme — Batch 3: Under the Hood

Five research-led technical essays in the approved 25-article programme. Original idea 1 remains excluded. This is the third layer in the editorial stack: main → PR #46 (Batch 1) → PR #47 (Batch 2) → Batch 3. The Batch 2 branch was fast-forwarded to a non-destructive merge of both histories, and PR #47 was retargeted to Batch 1. Batch 3 includes the current Batch 2 branch.

## Editorial plan and evidence

| Original # | Essay | Technical argument | Approx. words | Source notes |
|---:|---|---|---:|---:|
| 13 | The Illusion of Intelligence | Separate perception, memory, decision, pathfinding and execution. Believable opponents require limited knowledge and readable behaviours rather than maximal intelligence. | 2864 | 4 |
| 14 | The Stubborn Problem of Shader Stutter | Explain shaders and pipeline-state preparation, frame intervals, cold and warm caches, hardware differences and distribution-side delivery. Do not equate all hitches with compilation. | 2903 | 6 |
| 15 | The Engineering of a Living World | Persistent identity and state, event propagation, schedules, levels of simulation detail, emergence and quest invariants. | 2959 | 4 |
| 16 | How Video Games Manipulate Time | Distinguish real time, fixed simulation ticks, presentation, time scaling, rewind, rollback and determinism. | 2809 | 4 |
| 17 | The Architecture of a Roguelike | Separate RNG streams, versioned seeds, layout graphs, geometric validation, encounter budgets, persistent progression and regression tests. | 3129 | 3 |

Total: approximately 14,664 prose words and 21 numbered source notes; five original SVG explanatory diagrams. Counts include headings and exclude source definitions; publisher estimates may differ.

## Research and review

- AI: Epic's AI Perception, Behavior Tree and AI framework documentation, Jeff Orkin's 2006 GDC session on F.E.A.R. The planning example is an illustrative model, not a reproduction of the game's implementation.
- Rendering: Microsoft Direct3D 12 pipeline-state documentation, Khronos Vulkan pipeline-cache sample, Epic PSO precaching and stuttering documentation, Microsoft June and November 2026 Advanced Shader Delivery announcements and Epic's state-object database documentation. Store/device support should be checked again at publication; planned support is not presented as available. The 16 ms and 80 ms example is explicitly hypothetical.
- World simulation: Warhorse Studios' 2026 GDC session abstract, Epic Mass framework documentation, RimWorld and Dwarf Fortress official descriptions. The architecture is an original illustrative model, not a claim about proprietary source code.
- Time: Glenn Fiedler's 2004 fixed-timestep article, Godot interpolation documentation and GGPO SDK/developer guide. Fixed timesteps alone do not guarantee determinism; rollback does not remove network latency. Tick numbers are explanatory, not measured.
- Generation: Godot RNG documentation and Shaker, Togelius and Nelson's 2016 procedural-content-generation textbook, including its constructive dungeon chapter. Distinguish guaranteed graph connectivity from actual gameplay reachability and sampled testing from proof. The Harrowick example proposes checks without claiming they already exist.

Technical sources include official engine documentation, primary conference abstracts and original educational material. This is an editorial synthesis, not a replication of any proprietary implementation or a performance benchmark. Conference details were checked against abstracts where a full recording was not reviewed.

British/Indian spelling and Fourth Frame editorial conventions are retained. Illustrative algorithms are written as prose or numbered pseudocode so the native article renderer can handle them. Each essay includes a source note section, table-of-contents marker, deck, SEO description, summary, category, topic tags, and four related-story links. Some related articles refer to Batches 1 or 2 and must be published before this batch. No same-batch forward dependency is introduced. No major story spoilers, invented firsthand sessions, publication date, or third-party images are added.

## Original diagrams

Five original SVG source files under assets/images are embedded in the corresponding essays with alt text and visible credit. Their provenance is recorded in IMAGE-RIGHTS.md. They are explanatory diagrams, not commercial game art or collected measurements. Existing CSS cover classes are reused; no additional cover art is included.

## Stack-aware publication procedure

Keep each PR draft until its native publisher outputs and tests have been reviewed. Start with Batch 1, then Batch 2, then Batch 3.

1. On Batch 1's branch, run its publishing helper, review and commit generated changes. Merge PR #46 using a merge commit where possible, preserving ancestry; keep the branch until its dependent PR is retargeted.
2. Bring the latest Batch 1 commits into the Batch 2 branch (and sync main if needed). Retarget PR #47 to main once Batch 1 is merged and confirm its diff contains only Batch 2's changes. Run its helper and commit the generated output. Merge with ancestry preserved.
3. Bring the latest Batch 2 commits into Batch 3 and retarget this PR to main when Batch 2 is merged. Confirm the diff before generating Batch 3.

If squash merging is required, the original parent commits will not necessarily be ancestors of main. Rebase or rebuild the child branch against the merged result, preserving its own changes, and inspect the PR diff before merging. Do not delete a parent branch while a dependent PR still targets it.

From the Batch 3 branch, after the ten predecessor articles are registered and their HTML exists:

    python scripts/publish_long_form_batch_03.py --dry-run
    python scripts/publish_long_form_batch_03.py

The helper refuses missing predecessors and already or partially published batches. It delegates to the existing native publisher, inserts articles in reverse editorial order, refreshes the bulk editing snapshot and runs the existing rendering and exchange tests. It will not overwrite an uncommitted bulk-edit snapshot. If interrupted after writes begin, inspect the working tree before retrying; never discard unrelated work.

## Verification and limitations

Checked each new source against the 94-entry existing article registry plus the ten earlier drafts in the stacked ancestry: unique slugs, required metadata, unique tags, existing or predecessor related-story targets, matched source definitions and references, contents marker, target word count and embedded diagram paths. All five passed. Diagram files were checked for SVG root, viewBox and accessibility descriptions. Visual browser rendering and native Python publication/regression tests were not run: direct Git cloning failed DNS resolution in this environment. Native dry-run, generated HTML, registry, homepage, search index and sitemap changes remain pending, as do full browser and deployment checks. Do not merge the draft as if those checks had passed.
