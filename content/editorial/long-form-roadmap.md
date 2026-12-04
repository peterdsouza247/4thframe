# Fourth Frame long-form editorial programme

Approved scope: 25 essays in five batches of five. Original idea 1 (When Video Games Become Homework) is excluded. Original idea numbers are retained for tracking. Editorial aim: 2,600–4,000 words per essay, not counting endnotes. Research is distinguished from commentary and firsthand experience; use British/Indian English and the repository's editorial voice guide.

## Batch 1 — Flagship essays

| Original # | Essay | Editorial thesis and limits |
|---:|---|---|
| 28 | AI Can Build a Game. Can It Make One Fun? | Production speed and correctness cannot establish experiential quality. Compare four documented indie projects, MDA, self-determination theory and exploratory playtesting. No invented playtest outcomes or causal claims from the industry survey. |
| 3 | Why We Care About People Who Don't Exist | Distinguish identification, transportation and parasocial relationships. Examine companions as participants in shared activity, authored consistency, responsibility and bounded generative dialogue. Gate major Mass Effect 2 spoilers. |
| 11 | The Anatomy of Perfect Combat | Explain responsiveness, simulation ticks, state transitions, collision, input buffers, cancellation and feedback. Illustrative timings are not measurements. Focus on readable and learnable combat; perceived power is a separate Batch 4 essay. |
| 21 | The Tyranny of Convenience | Separate decision-making, atmosphere, administrative friction and access barriers. Examine first trips versus repeated routes, interfaces, failure and accessibility. Distinct from the existing WoW-specific article and the later discovery essay. |
| 30 | Do We Actually Own Our Video Games? | Separate copyright, possession, licence and functional access. Compare The Crew shutdown and The Crew 2 offline mode, DRM-free installers and alternative service architectures. Date legal claims; do not present policy proposals as law. |

### Research and editorial record

- AI: GDC November 2026 survey preview; Hunicke, LeBlanc and Zubek's MDA paper; Ryan, Rigby and Przybylski's 2006 motivation research; Fourth Frame's existing documented design notes. Examples of experimental design are hypothetical, not new firsthand trials.
- Companion psychology: Lewis, Weber and Bowman (2008); research on avatar identification (2016), adult attachment (2021) and parasocial experiences (2026). The essay distinguishes association from diagnosis and authored fictional affection from reciprocal relationships.
- Combat: Swink's Game Feel, Godot's physics and latency documentation, Sloclap's official explanation of Sifu, Microsoft's accessibility guidelines and Capcom's training manual. Technical examples use generic architectures rather than claiming private knowledge of commercial game source code.
- Convenience: Fourth Frame's World of Warcraft analysis, Ryan et al., Naughty Dog's accessibility documentation and Microsoft's guidelines. The four-part friction framework is original editorial analysis, not a validated scientific classification.
- Ownership: Ubisoft's original closure announcement and later hybrid-mode release and patch notes, Valve's subscriber terms, GOG's preservation programme, California AB 2426 and the European Commission's 16 June 2026 response. Recheck policy developments at publication. Architecture descriptions are explicitly hypothetical.

The sources are linked as numbered notes in each article. This is an editorial evidence base, not a systematic literature review. Some research was checked using bibliographic records and abstracts, rather than full-text appraisal. No unlicensed imagery or invented firsthand experience is included.

## Batch 2 — The psychology of play

| Original # | Essay | Distinct scope |
|---:|---|---|
| 5 | Why Some Games Feel Like Coming Home | Nostalgia, place attachment, familiarity and restoration; distinguish from coping and avoidance. |
| 6 | The Psychology of Loot: The Science of Wanting More | Reward schedules, uncertainty, scarcity, loot economies and monetised randomness; avoid reductive dopamine explanations. |
| 7 | Why We Keep Starting Games We Never Finish | Novelty, choice, unfinished goals, backlogs and character-building; distinguish possible mechanisms from proven causes. |
| 8 | Escapism: When Is It Healthy? | Recreational escape, emotion regulation, recovery and avoidance; distinguish correlations from causal effects. |
| 9 | Can a Video Game Make Us Better People? | Empathy, moral rehearsal, perspective-taking and evidence for transfer beyond games; avoid sweeping moral claims. |

## Batch 3 — Under the hood

| Original # | Essay | Distinct scope |
|---:|---|---|
| 13 | The Illusion of Intelligence | Behaviour trees, state machines, utility systems, perception, coordination and believable enemy behaviours. |
| 14 | The Stubborn Problem of Shader Stutter | Compilation, pipeline state, caches, driver differences and current mitigation techniques. Avoid invented financial cost. |
| 15 | The Engineering of a Living World | Schedules, persistence, simulation budgets, interactions and emergent events; separate individual agent AI from world-scale coordination. |
| 16 | How Video Games Manipulate Time | Ticks, delta time, interpolation, time dilation and rollback; separate perceived time from simulation time. |
| 17 | The Architecture of a Roguelike | Seeded randomness, generation constraints, reproducibility, balance, replayability and procedural debugging. |

## Batch 4 — The relationship between player and designer

| Original # | Essay | Distinct scope |
|---:|---|---|
| 10 | When the Optimal Way to Play Is the Least Fun | Dominant strategies, optimisation and incentives; distinguish from loot psychology. |
| 20 | The Art of Making Players Feel Powerful Without Making Them Powerful | Presentation, enemy reactions, perceived efficacy and power fantasy; build on the combat essay without repeating its input pipeline. |
| 22 | The Beauty of Being Lost: The Death of Discovery | Curiosity, wayfinding, map knowledge and optional guidance; focus on discovery rather than all convenience features. |
| 24 | The Illusion of Choice: The Paradox of Player Freedom | Agency, meaningful constraints, authored choices, consequence and illusion; gate major story outcomes. |
| 25 | The Art of Wasting the Player's Time | Repetition, rituals, grind, pacing and artificial duration; avoid resurrecting the excluded battle-pass article as the main subject. |

## Batch 5 — Engineering, economics and sustainability

| Original # | Essay | Distinct scope |
|---:|---|---|
| 18 | The Hidden Complexity of a Save Game | Serialisation, schema evolution, atomic writes, migrations, corruption, platform/cloud conflicts. |
| 19 | The Technology Behind Seamless Worlds | Streaming, memory, LOD, asynchronous loading, traversal and profiling. |
| 29 | The AAA Production Trap: The Case for Smaller Games | Costs, organisational coordination, risk and sustainable scope; avoid equating size with quality. |
| 31 | The Death of the Finished Game | Release culture, testing, technical debt, live-service evolution and post-launch responsibility; distinguish from ownership at shutdown. |
| 32 | Why Mobile Gaming Deserves Better | Touch input, interruptions, accessibility, monetisation, platform incentives and creative opportunity. |

## Publication procedure — Batch 1

Five complete Markdown drafts live in content/drafts. Each includes SEO description, homepage summary, category, tags, deck, existing related-story slugs, cover label, existing CSS cover class, contents menu and source notes. No new publication date is asserted. These drafts use the existing CSS illustration system; no additional image rights are required. Custom original cover artwork and explanatory illustrations remain optional editorial enhancements, not part of this batch.

The dedicated helper below is intentionally not a new publisher. It preflights all five sources using the current repository publisher, then delegates registration, HTML generation, homepage cards, sitemap, search and metadata to it. It also refreshes the bulk editing file and runs the existing rendering and exchange tests. Use the branch or a fresh worktree, not main. Review the diff and existing CI failures before merging.

From repository root:

    python scripts/publish_long_form_batch_01.py --dry-run
    python scripts/publish_long_form_batch_01.py

Review generated files before committing. The helper does not commit, push or deploy. It refuses partial or already-registered batches to avoid overwriting existing articles. If interrupted after publication begins, inspect and restore generated files in the dedicated worktree before retrying. Do not discard unrelated changes.

### Review status

Draft prose and metadata reviewed; article slug uniqueness, existing related-story targets, internal article links, source note numbering, contents markers and spoiler delimiter balance checked against the 94-entry repository registry at draft preparation. All five contain approximately 2,600–2,800 words excluding source definitions. Sources include direct primary documentation and peer-reviewed bibliographic references. An independent human editorial review and recheck of time-sensitive policy claims remain recommended. Full Python publisher, browser layout, link/SEO and deployment tests must be run on a checkout before publication.
