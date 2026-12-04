# Fourth Frame

A dependency-free editorial portfolio for GitHub Pages. The homepage groups long reads and lists. Articles are editable drafts; review their wording, first-person recollections and factual claims before presenting them as final published pieces.

## Repository and Pages

Target repository: `git@github.com:peterdsouza247/4thframe.git`.

The site is deployed to `https://peterdsouza247.github.io/4thframe/` by the **Deploy website-only Fourth Frame** workflow. In Settings → Pages, set Build and deployment → Source to **GitHub Actions**. Never deploy the repository root: editorial sources and book-production files must not be served. The workflow stages only allowlisted website files and fails if hidden routes or discovery entries are present. For preview, run `python scripts/stage_pages.py` and serve `.pages-site`.

The committed HTML is static, but the website-only staging step is required to enforce editorial visibility. See [editorial visibility](content/editorial/book-visibility.md) for configuration and safe publication.

## Edit every article in one Markdown file

Open **`content/articles-edit.md`** to edit all registered articles in one place: long reads, lists, screen articles and design notes. Each article has a quoted `title`, search `description`, homepage `summary`, optional `deck` (the line under its title), and its full Markdown body. Search for a title to jump to it. Keep the `fourth-frame` comments and article slugs intact.

The two scripts need **Python 3.10 or later**, with no additional packages. Run them from a checkout of the repository:

```bash
# Optional: refresh the editing file from the current site before you start.
# This replaces the file, so save or import any edits in it first.
python3 scripts/export_articles.py --overwrite

# Edit content/articles-edit.md in your preferred text editor.

# Show the differences and validate them without changing the site.
python3 scripts/import_articles.py --dry-run

# Apply your edits and rebuild search, metadata and related-story titles.
python3 scripts/import_articles.py

# Inspect the result before committing and pushing as usual.
git diff
```

Both commands accept a custom Markdown path, for example `python3 scripts/export_articles.py my-articles.md` and `python3 scripts/import_articles.py my-articles.md --dry-run`. Relative paths are resolved from the repository root, even when you launch the script from another directory. Export refuses to overwrite an existing file unless you pass `--overwrite`.

Export reads the **current HTML**, including older articles without Markdown sources, so it does not replace newer site copy with an old draft. Import updates only articles you edited, synchronises their draft Markdown sources (creating one for older articles), preserves the page shell and artwork, updates applicable homepage copy and reading times, and refreshes search, social metadata, structured data, related-story titles and sitemap modification dates. It refreshes the editing file's snapshots after a successful import, so importing it again writes nothing.

The import validates all changed articles and rebuilds the site in a temporary copy before writing anything. Missing local pages/images, broken source references, damaged section markers or a newer version of an edited article stop the import. If an article changed since export, save your offline changes separately, refresh the export and reapply that article's edits; there is no automatic overwrite of newer copy. An unchanged export also writes nothing.

Keep Markdown headings, links, lists, image credits, `[TOC]`, numbered source notes and spoiler markers in place while editing their wording. The exported `:::spoiler-note`, `:::list-intro` and `:::reporting-sources` blocks preserve existing special formatting; retain their closing markers. URLs and slugs are fixed by this workflow. It updates existing articles; use `add_article.py` for new ones. Guide pages have their own source/build workflow and are not included in the article bundle. Import does not commit, push or deploy changes.

To test the workflow, run `python3 scripts/test_article_exchange.py` and `python3 scripts/test_article_rendering.py`. The exchange tests cover all current articles, no-op round trips, source syncing, metadata edits, dry runs, stale snapshots and rejected imports.

## Reviews and editorial voice

The [Fourth Frame editorial voice guide](EDITORIAL-VOICE.md) is the starting point for review writing and wider copy edits. The new [Reviews archive](reviews/index.html) collects nine articles adapted from the author's original game reviews and God of War notes.

Review Markdown lives in `content/drafts/`, with `Games / Review` as the visible category and `Reviews` as a topic tag. Review entries currently retain `type: Long read` for compatibility with the existing static publisher; this is intentional.

**Editing existing reviews:** first run `python3 scripts/export_articles.py --overwrite` to refresh the bulk editable snapshot, then use `python3 scripts/import_articles.py --dry-run` and `python3 scripts/import_articles.py`. Keep source drafts as editorial references. Run `python3 scripts/voice_audit.py` to flag possible boilerplate phrases without modifying any content.

The new `scripts/test_reviews.py` validates article registry entries, local review pages, review navigation, sitemap and search metadata.

## Prepare publication through GitHub Actions

Merge the publication workflow and the approved article-source PRs into `main` first. New article Markdown belongs in `content/drafts/<slug>.md`. For the existing five-batch editorial stack, merge the source branches in order (PRs #46–50), preserving ancestry and retargeting the next PR to `main` after its predecessor merges. Do not run the old per-batch generators if using this workflow instead.

1. In Settings → Actions → General → Workflow permissions, enable **Allow GitHub Actions to create and approve pull requests**. The workflow requests only contents and pull-request write permission, and never approves or merges its own PR.
2. Open Actions → **Prepare publication PR** → Run workflow, using the `main` branch.
3. Set the article selection to `programme` for the approved 25 essays, `rebuild` to refresh existing registered pages without adding new drafts, or comma-separated draft slugs to publish a specific selection. Check `plan_only` for a no-write preflight.
4. Run the workflow. It checks out current main, checks source metadata and dependencies, protects unimported bulk-editor changes, generates selected missing pages, refreshes registry/homepage/README/sitemap and search/metadata/guides/reviews, exports the bulk editing snapshot, then runs the publication, rendering, exchange and review checks. Registered articles retain their existing live HTML copy.
5. If tests pass and files changed, the workflow commits everything to a unique `publication/generated-<run-id>-<attempt>` branch and opens a non-draft PR against main. The Actions summary links to the PR. Review it, approve any GitHub-requested workflow runs, and merge manually when the required checks pass.

No changes are pushed directly to main. A failed generation or test produces no generated PR; inspect the Actions log. A no-change run succeeds without creating a PR. An existing open generated publication PR blocks another run to avoid competing generated diffs. If main advances during the build, rerun against the new main. If PR creation is denied after pushing the branch, inspect Actions permissions and open a PR from the generated branch manually, or rerun after correcting the permission. GitHub may require approval of CI runs triggered by a PR created with its workflow token.

The workflow publishes only explicitly selected drafts, not every Markdown file in the repository. It refuses missing sources, inconsistent registry/page state, missing images, unresolved related-story dependencies and unapplied changes to the bulk editor (including committed edits). Apply those edits through the existing importer before rebuilding. Existing registered pages are not regenerated from potentially stale draft text.

The equivalent local commands, from a clean checkout, are:

    python scripts/prepare_publication.py --articles programme --plan-only
    python scripts/prepare_publication.py --articles programme

The local script does not create a branch, commit, push or merge; the Actions workflow performs the PR handoff. Review generated changes before committing locally.

## Editing articles

Article files (updated by `scripts/add_article.py`):

<!-- article-files:start -->
- telltales-batman-reinvention: `stories/telltales-batman-reinvention/index.html`
- halo-starting-over: `stories/halo-starting-over/index.html`
- mass-effect-revisited: `stories/mass-effect-revisited/index.html`
- warcraft-iii-heroes: `stories/warcraft-iii-heroes/index.html`
- replay-warcraft-iii-campaigns: `stories/replay-warcraft-iii-campaigns/index.html`
- vampires-in-gaming: `stories/vampires-in-gaming/index.html`
- wolverine-storylines: `stories/wolverine-storylines/index.html`
- best-j2me-games: `stories/best-j2me-games/index.html`
- j2me-mobile-gaming-history: `stories/j2me-mobile-gaming-history/index.html`
- underrated-nes-games: `stories/underrated-nes-games/index.html`
- consoles-deserved-better: `stories/consoles-deserved-better/index.html`
- cancelled-games-masterpieces: `stories/cancelled-games-masterpieces/index.html`
- when-the-world-stopped-being-the-point: `stories/when-the-world-stopped-being-the-point/index.html`
- what-made-elden-ring-great: `stories/what-made-elden-ring-great/index.html`
- mmos-that-transported-us: `stories/mmos-that-transported-us/index.html`
- why-pantheons-ai-story-feels-so-personal: `stories/why-pantheons-ai-story-feels-so-personal/index.html`
- why-heroes-is-still-worth-watching: `stories/why-heroes-is-still-worth-watching/index.html`
- who-is-a-football-club-for: `stories/who-is-a-football-club-for/index.html`
- platforming-gems-worth-revisiting: `stories/platforming-gems-worth-revisiting/index.html`
- best-nes-famicom-shooters: `stories/best-nes-famicom-shooters/index.html`
- retro-game-collections-worth-playing: `stories/retro-game-collections-worth-playing/index.html`
- best-vr-games-ever: `stories/best-vr-games-ever/index.html`
- grand-theft-auto-evolution-gta-vi: `stories/grand-theft-auto-evolution-gta-vi/index.html`
- house-of-x-powers-of-x-review: `stories/house-of-x-powers-of-x-review/index.html`
- best-jonathan-hickman-comics: `stories/best-jonathan-hickman-comics/index.html`
- best-grant-morrison-comics: `stories/best-grant-morrison-comics/index.html`
- best-alan-moore-comics: `stories/best-alan-moore-comics/index.html`
- best-ed-brubaker-comics: `stories/best-ed-brubaker-comics/index.html`
- best-brian-k-vaughan-comics: `stories/best-brian-k-vaughan-comics/index.html`
- comic-book-writers-worth-following: `stories/comic-book-writers-worth-following/index.html`
- christy-marx-jem-conan-games: `stories/christy-marx-jem-conan-games/index.html`
- why-indian-game-studios-struggle: `stories/why-indian-game-studios-struggle/index.html`
- yoddha-the-warrior-indias-early-pc-game: `stories/yoddha-the-warrior-indias-early-pc-game/index.html`
- battledust-forgotten-indian-fighting-game: `stories/battledust-forgotten-indian-fighting-game/index.html`
- why-dragon-age-original-trilogy-mattered: `stories/why-dragon-age-original-trilogy-mattered/index.html`
- best-bioware-games-ranked: `stories/best-bioware-games-ranked/index.html`
- mass-effect-universe-what-could-have-been: `stories/mass-effect-universe-what-could-have-been/index.html`
- games-to-play-instead-of-mass-effect-5: `stories/games-to-play-instead-of-mass-effect-5/index.html`
- best-browser-easter-eggs-hidden-games: `stories/best-browser-easter-eggs-hidden-games/index.html`
- genji-dawn-of-the-samurai-retrospective: `stories/genji-dawn-of-the-samurai-retrospective/index.html`
- short-satisfying-games-between-gta-vi-sessions: `stories/short-satisfying-games-between-gta-vi-sessions/index.html`
- best-platformer-games-to-play-2026: `stories/best-platformer-games-to-play-2026/index.html`
- jojo-bizarre-adventure-watch-guide-spoiler-recaps: `stories/jojo-bizarre-adventure-watch-guide-spoiler-recaps/index.html`
- samurai-x-rurouni-kenshin-1996-retrospective: `stories/samurai-x-rurouni-kenshin-1996-retrospective/index.html`
- saber-rider-star-sheriffs-retrospective: `stories/saber-rider-star-sheriffs-retrospective/index.html`
- conan-the-adventurer-cartoon-retrospective: `stories/conan-the-adventurer-cartoon-retrospective/index.html`
- double-dragon-1993-cartoon-retrospective: `stories/double-dragon-1993-cartoon-retrospective/index.html`
- gundam-anime-watch-order-beginners-guide: `stories/gundam-anime-watch-order-beginners-guide/index.html`
- naruto-anime-watch-guide-filler-recaps: `stories/naruto-anime-watch-guide-filler-recaps/index.html`
- dragon-age-veilguard-review: `stories/dragon-age-veilguard-review/index.html`
- jedi-survivor-review: `stories/jedi-survivor-review/index.html`
- mass-effect-legendary-edition-review: `stories/mass-effect-legendary-edition-review/index.html`
- elden-ring-personal-review: `stories/elden-ring-personal-review/index.html`
- batman-arkham-asylum-review: `stories/batman-arkham-asylum-review/index.html`
- tomb-raider-2013-review: `stories/tomb-raider-2013-review/index.html`
- halo-reach-review: `stories/halo-reach-review/index.html`
- mortal-kombat-11-review: `stories/mortal-kombat-11-review/index.html`
- god-of-war-2018-review: `stories/god-of-war-2018-review/index.html`
- best-games-2026-ranked: `stories/best-games-2026-ranked/index.html`
- every-game-of-the-year-winner-reconsidered: `stories/every-game-of-the-year-winner-reconsidered/index.html`
- greatest-game-developers-and-teams: `stories/greatest-game-developers-and-teams/index.html`
- the-people-who-made-our-favourite-games-work: `stories/the-people-who-made-our-favourite-games-work/index.html`
- dragonlance-reading-guide: `stories/dragonlance-reading-guide/index.html`
- hearthstone-stories-expansions-adventures-guide: `stories/hearthstone-stories-expansions-adventures-guide/index.html`
- world-of-warcraft-stories-expansions-raids-guide: `stories/world-of-warcraft-stories-expansions-raids-guide/index.html`
- the-games-we-never-got-to-play: `stories/the-games-we-never-got-to-play/index.html`
- mdk-retrospective: `stories/mdk-retrospective/index.html`
- actraiser-retrospective: `stories/actraiser-retrospective/index.html`
- where-dc-movies-go-after-gunn-safran: `stories/where-dc-movies-go-after-gunn-safran/index.html`
- dc-standalone-stories-great-movies: `stories/dc-standalone-stories-great-movies/index.html`
- mass-effect-n7-day-galaxy-worth-caring-about: `stories/mass-effect-n7-day-galaxy-worth-caring-about/index.html`
- harrowick-when-more-gameplay-makes-a-game-worse: `stories/harrowick-when-more-gameplay-makes-a-game-worse/index.html`
- harrowick-three-heroes-one-thumb: `stories/harrowick-three-heroes-one-thumb/index.html`
- harrowick-making-darkness-a-game-mechanic: `stories/harrowick-making-darkness-a-game-mechanic/index.html`
- harrowick-when-enemy-telegraphs-become-visual-noise: `stories/harrowick-when-enemy-telegraphs-become-visual-noise/index.html`
- epoc-adding-a-third-dimension-to-a-2d-shooter: `stories/epoc-adding-a-third-dimension-to-a-2d-shooter/index.html`
- epoc-a-space-shooter-where-the-characters-grow-old: `stories/epoc-a-space-shooter-where-the-characters-grow-old/index.html`
- epoc-designing-a-spacecraft-players-care-about: `stories/epoc-designing-a-spacecraft-players-care-about/index.html`
- epoc-why-spacecraft-should-have-physical-presence: `stories/epoc-why-spacecraft-should-have-physical-presence/index.html`
- stancebreaker-making-turn-based-combat-feel-real-time: `stories/stancebreaker-making-turn-based-combat-feel-real-time/index.html`
- stancebreaker-combat-as-a-conversation: `stories/stancebreaker-combat-as-a-conversation/index.html`
- stancebreaker-indian-martial-arts-in-games: `stories/stancebreaker-indian-martial-arts-in-games/index.html`
- socialite-a-game-inside-a-social-network: `stories/socialite-a-game-inside-a-social-network/index.html`
- socialite-the-importance-of-meaningless-content: `stories/socialite-the-importance-of-meaningless-content/index.html`
- socialite-designing-a-detective-game-without-a-detective-button: `stories/socialite-designing-a-detective-game-without-a-detective-button/index.html`
- technically-sound-but-not-fun: `stories/technically-sound-but-not-fun/index.html`
- small-defects-that-make-games-feel-cheap: `stories/small-defects-that-make-games-feel-cheap/index.html`
- voltron-live-action-trailer-what-the-film-needs-to-get-right: `stories/voltron-live-action-trailer-what-the-film-needs-to-get-right/index.html`
- voltron-from-golion-to-legendary-defender: `stories/voltron-from-golion-to-legendary-defender/index.html`
- voltron-the-video-game-we-still-want: `stories/voltron-the-video-game-we-still-want/index.html`
- seven-game-series-that-refused-to-repeat-themselves: `stories/seven-game-series-that-refused-to-repeat-themselves/index.html`
- prince-of-persia-sands-trilogy-three-identities: `stories/prince-of-persia-sands-trilogy-three-identities/index.html`
- dragon-age-trilogy-experimentation-industry: `stories/dragon-age-trilogy-experimentation-industry/index.html`
- why-red-dead-redemption-is-worth-playing-before-gta-vi: `stories/why-red-dead-redemption-is-worth-playing-before-gta-vi/index.html`
- do-we-actually-own-our-video-games: `stories/do-we-actually-own-our-video-games/index.html`
- the-tyranny-of-convenience: `stories/the-tyranny-of-convenience/index.html`
- the-anatomy-of-perfect-combat: `stories/the-anatomy-of-perfect-combat/index.html`
- why-we-care-about-people-who-dont-exist: `stories/why-we-care-about-people-who-dont-exist/index.html`
- ai-can-build-a-game-can-it-make-one-fun: `stories/ai-can-build-a-game-can-it-make-one-fun/index.html`
- can-a-video-game-make-us-better-people: `stories/can-a-video-game-make-us-better-people/index.html`
- escapism-when-is-it-healthy: `stories/escapism-when-is-it-healthy/index.html`
- why-we-keep-starting-games-we-never-finish: `stories/why-we-keep-starting-games-we-never-finish/index.html`
- the-psychology-of-loot: `stories/the-psychology-of-loot/index.html`
- why-some-games-feel-like-coming-home: `stories/why-some-games-feel-like-coming-home/index.html`
- the-architecture-of-a-roguelike: `stories/the-architecture-of-a-roguelike/index.html`
- how-video-games-manipulate-time: `stories/how-video-games-manipulate-time/index.html`
- the-engineering-of-a-living-world: `stories/the-engineering-of-a-living-world/index.html`
- the-stubborn-problem-of-shader-stutter: `stories/the-stubborn-problem-of-shader-stutter/index.html`
- the-illusion-of-intelligence: `stories/the-illusion-of-intelligence/index.html`
- the-art-of-wasting-the-players-time: `stories/the-art-of-wasting-the-players-time/index.html`
- the-illusion-of-choice: `stories/the-illusion-of-choice/index.html`
- the-beauty-of-being-lost: `stories/the-beauty-of-being-lost/index.html`
- the-art-of-making-players-feel-powerful: `stories/the-art-of-making-players-feel-powerful/index.html`
- when-the-optimal-way-to-play-is-the-least-fun: `stories/when-the-optimal-way-to-play-is-the-least-fun/index.html`
- why-mobile-gaming-deserves-better: `stories/why-mobile-gaming-deserves-better/index.html`
- the-death-of-the-finished-game: `stories/the-death-of-the-finished-game/index.html`
- the-aaa-production-trap: `stories/the-aaa-production-trap/index.html`
- the-technology-behind-seamless-worlds: `stories/the-technology-behind-seamless-worlds/index.html`
- the-hidden-complexity-of-a-save-game: `stories/the-hidden-complexity-of-a-save-game/index.html`
- game-development-books-every-aspiring-developer-should-read: `stories/game-development-books-every-aspiring-developer-should-read/index.html`
- what-independent-developers-can-learn-from-aaa-studios: `stories/what-independent-developers-can-learn-from-aaa-studios/index.html`
- why-making-a-video-game-is-so-difficult: `stories/why-making-a-video-game-is-so-difficult/index.html`
- understanding-the-human-cost-of-video-game-development: `stories/understanding-the-human-cost-of-video-game-development/index.html`
- what-blood-sweat-and-pixels-teaches-us-about-making-games: `stories/what-blood-sweat-and-pixels-teaches-us-about-making-games/index.html`
- best-nonfiction-books-about-video-games: `stories/best-nonfiction-books-about-video-games/index.html`
- how-gta-vi-fits-an-entire-world-into-a-console: `stories/how-gta-vi-fits-an-entire-world-into-a-console/index.html`
- a-thousand-things-happening-at-once-gta-vi: `stories/a-thousand-things-happening-at-once-gta-vi/index.html`
- why-gta-vis-most-interesting-design-decision-is-a-relationship: `stories/why-gta-vis-most-interesting-design-decision-is-a-relationship/index.html`
- designing-for-the-player-who-refuses-to-follow-the-rules: `stories/designing-for-the-player-who-refuses-to-follow-the-rules/index.html`
- how-do-you-test-a-game-like-gta-vi: `stories/how-do-you-test-a-game-like-gta-vi/index.html`
- the-day-millions-of-people-tried-to-download-the-same-game: `stories/the-day-millions-of-people-tried-to-download-the-same-game/index.html`
- the-engineering-behind-gta-vis-visual-fidelity: `stories/the-engineering-behind-gta-vis-visual-fidelity/index.html`
- the-art-of-making-a-city-feel-alive: `stories/the-art-of-making-a-city-feel-alive/index.html`
- the-world-that-loads-before-you-see-it: `stories/the-world-that-loads-before-you-see-it/index.html`
- the-invisible-engineering-of-believable-human-movement: `stories/the-invisible-engineering-of-believable-human-movement/index.html`
- the-extraordinary-amount-of-work-behind-ordinary-things: `stories/the-extraordinary-amount-of-work-behind-ordinary-things/index.html`
- the-difference-between-a-beautiful-world-and-a-believable-one: `stories/the-difference-between-a-beautiful-world-and-a-believable-one/index.html`
- writing-two-protagonists-instead-of-one-hero: `stories/writing-two-protagonists-instead-of-one-hero/index.html`
- whose-character-is-it-anyway: `stories/whose-character-is-it-anyway/index.html`
- the-illusion-of-freedom-in-open-world-games: `stories/the-illusion-of-freedom-in-open-world-games/index.html`
- when-the-player-and-the-protagonist-disagree: `stories/when-the-player-and-the-protagonist-disagree/index.html`
- telling-an-intimate-story-in-an-enormous-world: `stories/telling-an-intimate-story-in-an-enormous-world/index.html`
- satirising-a-world-that-has-become-its-own-parody: `stories/satirising-a-world-that-has-become-its-own-parody/index.html`
- why-30-frames-per-second-can-be-a-deliberate-design-decision: `stories/why-30-frames-per-second-can-be-a-deliberate-design-decision/index.html`
- the-xbox-series-s-problem: `stories/the-xbox-series-s-problem/index.html`
- when-artificial-intelligence-physics-and-game-design-collide: `stories/when-artificial-intelligence-physics-and-game-design-collide/index.html`
- how-do-you-make-chaos-feel-fair: `stories/how-do-you-make-chaos-feel-fair/index.html`
- the-combinatorial-nightmare-of-open-world-quality-assurance: `stories/the-combinatorial-nightmare-of-open-world-quality-assurance/index.html`
- the-most-expensive-bugs-are-the-ones-nobody-can-reproduce: `stories/the-most-expensive-bugs-are-the-ones-nobody-can-reproduce/index.html`
- how-do-thousands-of-developers-build-one-game: `stories/how-do-thousands-of-developers-build-one-game/index.html`
- the-development-lifecycle-of-a-blockbuster-video-game: `stories/the-development-lifecycle-of-a-blockbuster-video-game/index.html`
- when-a-video-game-becomes-a-legacy-software-system: `stories/when-a-video-game-becomes-a-legacy-software-system/index.html`
- knowing-when-a-game-is-finished: `stories/knowing-when-a-game-is-finished/index.html`
- how-do-you-keep-the-worlds-most-anticipated-game-a-secret: `stories/how-do-you-keep-the-worlds-most-anticipated-game-a-secret/index.html`
- when-the-unfinished-game-becomes-public: `stories/when-the-unfinished-game-becomes-public/index.html`
- orchestrating-one-of-the-biggest-product-launches-in-history: `stories/orchestrating-one-of-the-biggest-product-launches-in-history/index.html`
- what-happens-when-launch-day-goes-wrong: `stories/what-happens-when-launch-day-goes-wrong/index.html`
- why-bigger-worlds-are-not-necessarily-better-worlds: `stories/why-bigger-worlds-are-not-necessarily-better-worlds/index.html`
- the-things-independent-developers-can-learn-from-gta-vi: `stories/the-things-independent-developers-can-learn-from-gta-vi/index.html`
- can-the-video-game-industry-sustain-games-of-this-scale: `stories/can-the-video-game-industry-sustain-games-of-this-scale/index.html`
- the-human-beings-behind-a-virtual-world: `stories/the-human-beings-behind-a-virtual-world/index.html`
- vice-city-and-the-power-of-cultural-identity: `stories/vice-city-and-the-power-of-cultural-identity/index.html`
- how-san-andreas-redefined-the-open-world: `stories/how-san-andreas-redefined-the-open-world/index.html`
- why-gta-iv-was-such-a-radical-departure: `stories/why-gta-iv-was-such-a-radical-departure/index.html`
- the-three-lives-of-gta-v: `stories/the-three-lives-of-gta-v/index.html`
- what-red-dead-redemption-taught-grand-theft-auto: `stories/what-red-dead-redemption-taught-grand-theft-auto/index.html`
- the-game-that-only-rockstar-could-afford-to-make: `stories/the-game-that-only-rockstar-could-afford-to-make/index.html`
<!-- article-files:end -->
- Homepage cards and order: `index.html`
- Shared layout and colors: `assets/style.css`
- Article tags and related-story links: `content/articles.json`
- Search interface: `search/index.html` and `assets/search.js`
- Generated search data: `search-index.json`
- Image sourcing and rights log: `IMAGE-RIGHTS.md`

To add an article, copy [`ARTICLE-TEMPLATE.md`](ARTICLE-TEMPLATE.md) to a new `.md` file, replace its sample copy and metadata, then run `python3 scripts/add_article.py path/to/article.md --dry-run` followed by `python3 scripts/add_article.py path/to/article.md`. The script rejects duplicate slugs and broken related-story references, creates the article page, adds a homepage card or list row, updates `content/articles.json`, `sitemap.xml` and the article-file list above, then refreshes search data, topic links, related stories, social tags and Article JSON-LD. Commit the new HTML and generated files together. The `.md` draft can also be committed if you want an editable source; the publisher does not require it to be in the repository.

The metadata header accepts `title`, `slug`, `type` (`Long read`, `List` or `Design note`), `description`, `summary`, `category`, `tags`, and optional `related`, `cover_label`, `art`, `section` and `published`. Tags and related slugs use JSON arrays of double-quoted strings. For a list, choose `type: "List"`; the script places it in Lists. For a TV or film essay, choose `type: "Long read"` and `section: "Screen"`; it appears in the homepage Screen section. Omit `published` until you know the actual publication date. Body Markdown supports paragraphs, `##`/`###` headings, bold, italics, inline code, links, simple lists and blockquotes. Separate lists and headings with blank lines. Raw HTML is escaped. For images, place the file in `assets/images/`, log its use in `IMAGE-RIGHTS.md`, and use a standalone line like `![Alt text](../../assets/images/example.jpg "Creator / source / licence")`. The script checks that the file exists and adds a caption. Long reads may include `[TOC]` on its own line to add a collapsible chapter menu and anchored headings. Numbered source notes use `[^1]` in the prose and a single-line `[^1]: Source text with [links](https://example.com)` definition below the article. Repeated references receive separate return links; missing, duplicate or unused definitions fail validation. Raw HTML remains escaped. Source notes and the chapter menu are excluded from search body text, and source definitions are excluded from estimated reading time. For other richer Markdown, edit the generated HTML before publishing.

After editing an existing article's HTML or its tags in `content/articles.json`, run `python3 scripts/build_content.py` to refresh search and article metadata. Search indexes full article text as well as titles, descriptions and tags. Changing a title or description in existing HTML still requires updating its other static `<title>`/Open Graph fields and homepage card manually. The publishing command automates these for new pages.

Give each article a unique `<title>`, description, H1, canonical URL and useful headings. Add its URL to `sitemap.xml`. Add publication and modification dates only when they are known. Search results are marked `noindex` to avoid indexing query pages; articles remain discoverable through ordinary HTML links and the sitemap. Tags are for readers and on-site search; they do not guarantee search-engine ranking.

The site uses a magazine-inspired masthead, warm paper and ink palette, and original CSS illustrations for its story covers. It currently has no licensed game imagery or social preview image. To add one, follow the rights and `<figure>` instructions in `IMAGE-RIGHTS.md`, then add an `og:image` only when the same permission covers sharing a social preview.

For optional private page analytics and public article view counters, see [`GOATCOUNTER.md`](GOATCOUNTER.md). Enter the counting URL once in `assets/analytics.js`; all pages already load the dormant template.

## Development Journal

The three *Masters of the Way* draft entries have editable Markdown in
`content/journal/`. Review the first-person wording and playtest claims before
merging this change. Their generated pages live in `stories/`, their cards in
the homepage Journal section, and their full text in site search.

After editing a draft, run for example:

```bash
python3 scripts/update_journal.py content/journal/when-the-fight-stopped-moving.md
```

The command regenerates its page, homepage card, tags, related links and search
index. For a new entry, use `ARTICLE-TEMPLATE.md` with `type: "Journal"`, save
it in `content/journal/`, then use `scripts/add_article.py` as above. Keep the
Markdown source with the generated HTML. The journal describes Peter's own
game and is identified as such on the homepage.

## Character guides

The Guides section lives at `guides/`. Edit `content/guides/screen.md` and `content/guides/comics.md`, then run `python3 scripts/build_guides.py`. Commit the source files, generated `content/guides.json`, and `guides/index.html` together. Each character is a three-column Markdown table row (`Character | Core | Extras`); separate core steps with `→` and optional notes with semicolons. The builder preserves the full wording as searchable text, produces static HTML cards for indexing and no-JavaScript reading, and checks that entries were parsed. The filter/sort interaction is in `assets/guides.js`. Update the edition date and scope notes when adding new releases or comics.

Search suggestions and punctuation-tolerant matching are shared by the article archive and character guides in `assets/search-utils.js`. Search matches forms such as `Spider-Man`, `Spider Man` and `spiderman`; suggestions use article titles/topics or character names/route steps.

The landing page now opens with world tiles; readers can move into a character list or search directly. Screen cards link to `guides/screen/`, where the existing 88 routes have native timeline disclosures, recommended/release/broad-era comparisons, watched checkboxes, progress bars, next-unwatched navigation, and shareable character links. Watch marks are stored only in that browser, by route and selection; links never carry progress. Storage and clipboard failures have fallbacks. Cal Kestis has no invented screen steps.

Edit `content/guides/screen-titles.json` for release/season-debut and broad-era metadata. `scripts/build_screen_guides.py` expands shorthand season labels using their preceding title. Combined selections remain together, and series debuts are not presented as exact episode dates. The source guide's editorial order remains the default. Native disclosures keep all routes readable without JavaScript. The new visual treatment respects reduced-motion preferences.

The first screen-lore pilot is the MCU at `guides/mcu/`, authored in `content/guides/mcu-lore.json`. It covers selected foundations and convergence points, with Earth, cosmic, and street-level story-strand navigation, character motives, institutions, and explicitly gated outcomes. Those strands share a continuity. This batch establishes the navigation and one lore pilot; expanded MCU coverage and a Star Wars lore guide are subsequent editorial batches. Both existing builders preserve the screen hub and MCU pilot alongside game guides.

## Game lore guides

Seventeen game-series guides live under `guides/`: Warcraft, Mass Effect, Diablo, Baldur’s Gate, Dragon Age, Gears of War, Halo, StarCraft, The Elder Scrolls, The Witcher, Metal Gear, The Legend of Zelda, Tomb Raider, Assassin’s Creed, Final Fantasy, Ultima, and Wing Commander. Edit their JSON sources in `content/guides/`, then run `python3 scripts/build_game_guides.py`. The ordered `content/guides/game-series.json` manifest controls which guides are generated. The builder renders static entry points, background, timeline entries, character routes and factions, and refreshes the catalogue, spoiler-safe search entries and sitemap. Both existing content builders reapply this output so regeneration preserves the game guides. Commit the JSON and generated HTML together. Set an optional `reviewed` date in a guide source when its content is checked; older guides retain their existing date.

The `milestones` list explicitly defines which event outcomes a reader may reveal. Completion settings for new guides reveal only that individual game; earlier-story recaps opt into their specific event IDs via each entry’s `recap_events` list. Andromeda is a separate branch and never unlocks trilogy outcomes. Search indexes entry-point text and character names only; plot recaps and development notes stay out of search excerpts. Without JavaScript, outcomes remain in explicitly labelled, closed disclosures. The interactive behaviour is in `assets/game-guides.js`, and responsive styling is in `assets/game-guides.css`. Entry-point recap buttons explicitly warn about spoilers before changing the milestone. Events can carry a `branch` label; guides with several branches get a branch filter. Zelda’s story sort groups branches without inventing a merged chronology.

`content/guides/game-roadmap.json` is empty because the agreed series now have guides. To add another, author its guide data and add the slug to the manifest. Each page explains its own scope: selected DLC, MMO updates, announced entries, and introductory-only coverage are clearly distinguished. Current Warcraft summaries cover the main historical arcs; the War Within and Midnight entries are launch orientation rather than a complete patch chronicle. Update source references and review dates with content changes.

Tomb Raider’s guide adds three visual era selectors: Classic, Legend and Survivor. Its four entry points include an optional co-op route. The timeline covers twelve main games, two co-op detours and two announced titles; story sorting groups the eras rather than merging revised histories. Original release years are kept separate from remaster editions. Ten profiles emphasize motives and relationships, with outcomes gated to individual games.

Ultima separates Britannia, Underworld and other-world routes, with five entry points, seventeen timeline entries and nine character profiles. Wing Commander has five entry points, seventeen timeline entries and ten profiles, distinguishing the carrier campaigns from Privateer and combat experiments. Both include edition advice and individually gated outcomes. The optional catch-up buttons name the earlier games whose endings they reveal; search excludes those recaps.

Assassin’s Creed adds five entry points and distinguishes historical setting order from the modern-day framing. Its timeline covers fourteen main historical adventures, Liberation, Freedom Cry and Black Flag Resynced, with sixteen character profiles. Final Fantasy adds six entry points, covers all sixteen numbered entries plus selected sequels, and groups connected stories without suggesting a shared universe. VII’s original and remake paths remain separate; Revelation is marked announced. Both guides use visual route selectors and individually gated story outcomes.

### Comics reading guides

- `guides/dark-knights-of-steel/`: original saga, editions, Allwinter and the sequel.
- `guides/absolute-universe/`: original six titles, expansions and crossover dependencies.
- Edit `content/guides/comic-series.json` and the matching Markdown files, then run `python3 scripts/build_comic_guides.py`. Full catalogue and article rebuilds also preserve these guides.
- The HoX/PoX review source is `content/drafts/house-of-x-powers-of-x-review.md`. Its spoiler block uses the syntax in `ARTICLE-TEMPLATE.md`; site search excludes that block.

### Comics author series

Five author spotlights (Jonathan Hickman, Grant Morrison, Alan Moore, Ed Brubaker and Brian K. Vaughan) and the linking listicle have editable Markdown in `content/drafts/`. Their matching reading guides are in `content/guides/`, registered in `comic-series.json` with `kind: "Writer"`. The comics builder renders author labels, book comparisons, guide catalogue cards, search entries and sitemap URLs.

To edit an existing spotlight, update its Markdown source, regenerate its body with `parse_markdown`, `render_body` and `article_html` from `scripts/add_article.py`, then run `python3 scripts/build_content.py`. The add command itself is for new slugs. Keep the Markdown `related` array and `content/articles.json` in sync. Review completion notes and edition contents when updating a guide; do not give a future release an assumed ending. The existing HoX/PoX review links back into this series.

## Design Notes

The former Development Journal has been replaced with standalone design essays. Use `type: "Design note"` for new essays. The `#journal` anchor is retained for bookmarks. Old journal pages and sources remain in Git history. New articles are editorial drafts awaiting review; no publication dates are assumed. Voltron articles are filed in Screen and use linked sources.
