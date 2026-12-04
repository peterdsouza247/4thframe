# Image rights checklist for Fourth Frame

This is a practical editorial workflow, not legal advice. Keep one row in the asset log below for every external image published on the site.

## How to add an image

1. **Find the original source and permission terms.** Prefer an official press kit that expressly allows editorial reuse, an image you have licensed, or your own image. For a game screenshot you capture, check the publisher's current game-content rules and whether the particular use fits them. An image on a press release or a search result is not automatically licensed for reuse.
2. **Record the rights details before uploading.** Note the creator/copyright holder, original URL, exact licence or permission, required credit text, any modification limits, and the date checked in the log below. Keep a copy of permission terms.
3. **Prepare the file.** Export a reasonably sized WebP/JPEG for a photo or screenshot, or PNG where transparency or text needs it. Give it a descriptive filename such as `telltale-batman-john-doe.webp` and put it in `assets/images/`. Commit it with the article.
4. **Add the image and visible credit.** Use a `<figure>` containing an `<img>` and a `<figcaption>`. The alt text describes what the image shows; the caption gives the source and the rights/credit notice. Link the source and the licence when the terms require it.
5. **For a social preview, check that the permission covers that use too.** Only then add an absolute `og:image` URL and `og:image:alt` to the article's `<head>`. A separate 1200×630 export usually works well. Do not add a preview image that is not actually hosted at that URL.

Example for a **licensed** image (replace every bracketed field with real, verified details):

```html
<figure class="article-figure">
  <img src="../../assets/images/descriptive-name.webp"
       width="1200" height="675" loading="lazy" decoding="async"
       alt="Describe the visible scene and what matters in this article">
  <figcaption>
    Image: <a href="ORIGINAL-SOURCE-URL">Title or original source</a>
    by Creator, used under <a href="LICENCE-URL">exact licence</a>.
    Cropped for layout.
  </figcaption>
</figure>
```

For a Creative Commons image, follow the [Creative Commons TASL guidance](https://creativecommons.org/reusing-cc-licensed-content/): **Title, Author, Source and Licence**, plus indicate edits. A generic “Image: Google” or “© DC” credit does not provide reuse permission.

For a game screenshot, a caption might say “Screenshot captured by Peter D’Souza from *Game Title*. Game imagery © [verified rights holder].” The **permission basis** belongs in the asset log; this caption does not itself grant permission. For comic covers, check DC's or the relevant publisher's written terms or seek permission, especially for homepage decoration or social preview crops.

India's [Copyright Act, section 52](https://copyright.gov.in/Copyright_Act_1957/chapter_xi.html) includes fair-dealing provisions for criticism or review, but whether a particular image use qualifies depends on context. Seek permission when the image is merely decorative or the terms are uncertain.

## Safest sources, in order

1. **An official press kit or media library with written reuse terms.** Save the page URL and a PDF or screenshot of the licence terms as they appeared when downloaded.
2. **Your own gameplay screenshot**, used to illustrate criticism, review, or reporting about that game. The underlying game art remains copyrighted; your capture does not make it public domain. Use only what the article needs and check the publisher's current content policy.
3. **A Creative Commons or public-domain image.** Verify the exact licence on the original host, comply with attribution and modification rules, and avoid licences that prohibit commercial use if the site may carry ads.
4. **Written permission from the copyright owner or their press agency.** Retain the email or licence agreement.

Do not treat Google Images, Pinterest, Reddit, a wiki, a fan account, a wallpaper site, a retailer listing, or another publication as a licence. They may help locate the original owner, but they do not normally grant reuse rights.

## Editorial-use test

Before relying on fair dealing or fair use, ask:

- Is the image directly discussed or genuinely necessary to illustrate the criticism, review, or reporting?
- Are you using only the number, size, and resolution reasonably needed for that purpose?
- Does the article add analysis rather than using the image as decoration or a substitute for official art?
- Have you credited the game, publisher/copyright owner, and source?
- Does the use avoid implying that the publisher sponsors or endorses Fourth Frame?
- Could the image contain separately licensed music, celebrity likenesses, sports branding, artwork, or other third-party material?

If an image is only there to make the homepage look attractive, obtain an express licence or use original commissioned/generated abstract art instead of relying on an editorial exception.

## Publisher notes

- **Halo / Microsoft:** Follow the Game Content Usage Rules linked from [Microsoft's copyright permissions page](https://www.microsoft.com/en-us/legal/intellectualproperty/copyright/permissions) before publication. Use the game title referentially and do not make Fourth Frame look official or Microsoft-endorsed.
- **Mass Effect / EA:** [EA's current content policy](https://help.ea.com/en/articles/security-and-rules/ea-content-policy/) permits certain fan sites and passive banner-ad monetisation subject to its conditions, but warns against implying affiliation, merging EA branding with your own, and using third-party licensed material. Follow its required disclaimer when displaying EA game content.
- **Batman / DC:** [DC's terms](https://www.dc.com/terms) protect images and other site content. A DC website image, comic cover, or promotional still should not be assumed to be a free press asset. Check an explicit media-use licence or obtain permission.
- Policies can change. Recheck the source page when adding an image, not just when this checklist was written.

## Asset log

| File | Article | Copyright owner | Original source URL | Permission/licence basis | Required credit | Date checked |
| --- | --- | --- | --- | --- | --- | --- |
| Example: `halo-combat.jpg` | Halo reboot | Microsoft | Official source URL | Xbox content policy / editorial commentary | © Microsoft / Xbox Game Studios | YYYY-MM-DD |

### Game launcher artwork — 21 November 2026

- `assets/images/stancebreaker-icon-2026.png`: 512px export of the original pixel-art launcher artwork generated for Peter D’Souza's Stancebreaker project. Subject: Reyes, red boxing gloves and combat cards. Used in the development journal with the project owner's authorisation; no third-party game screenshot or logo.
- `assets/images/harrowick-icon-2026.png`: 512px export of the original pixel-art launcher artwork generated for Peter D’Souza's Harrowick project, using its existing lantern emblem as reference. Subject: a hooded escort with a brass lantern. Used in the development journal with the project owner's authorisation; key art, not a newly announced playable character.
- Sources and export settings are documented in the games' `docs/ICON_ART.md` files. No external press-kit imagery is included.

### Fourth Frame original engineering diagrams — December 2026

The five SVG diagrams below were authored as original vector graphics for the Under the Hood editorial batch. They are illustrative models, not screenshots, reproductions of proprietary code, copied figures, or measurements from commercial games. Source files are retained in the repository. Credit in the article: Fourth Frame / original explanatory diagram. No third-party images or fonts are embedded; the diagrams use ordinary system font fallbacks.

| File | Article | Subject |
| --- | --- | --- |
| `assets/images/ff-ai-decision-cycle.svg` | The Illusion of Intelligence | Perception, memory, decision, execution and world feedback |
| `assets/images/ff-frame-hitch.svg` | The Stubborn Problem of Shader Stutter | Hypothetical 16 ms intervals and an 80 ms interruption |
| `assets/images/ff-living-world.svg` | The Engineering of a Living World | Shared persistent state and simulation levels of detail |
| `assets/images/ff-time-ticks.svg` | How Video Games Manipulate Time | Fixed simulation ticks and interpolated presentation |
| `assets/images/ff-dungeon-graph.svg` | The Architecture of a Roguelike | Hypothetical required dungeon route and optional branches |

### Fourth Frame original design diagrams — December 2026

Five original explanatory SVG graphics for the fourth long-form batch. These depict hypothetical examples and editorial models, not measurements, screenshots or reproductions of third-party figures. No external artwork or fonts are embedded. The source files remain editable in the repository. Credit: Fourth Frame / original explanatory diagram.

| File | Article | Subject |
| --- | --- | --- |
| `assets/images/ff-optimisation-incentives.svg` | When the Optimal Way to Play Is the Least Fun | Hypothetical reward rates of 3, 2.4 and 2.25 tokens per minute |
| `assets/images/ff-perceived-power.svg` | The Art of Making Players Feel Powerful Without Making Them Powerful | Equal damage with different feedback |
| `assets/images/ff-discovery-loop.svg` | The Beauty of Being Lost | Curiosity, route selection, evidence and updated knowledge |
| `assets/images/ff-choice-convergence.svg` | The Illusion of Choice | Converging story paths with persistent consequences |
| `assets/images/ff-player-time.svg` | The Art of Wasting the Player's Time | Hypothetical 40-minute session allocation |

### Fourth Frame original engineering and industry diagrams — December 2026

Five original SVG explanatory graphics for Batch 5, depicting illustrative models and hypothetical arithmetic rather than screenshots, measured performance, copied figures or published budgets. No third-party images or fonts are embedded. The source vectors remain editable. Credit: Fourth Frame / original explanatory diagram.

| File | Article | Subject |
| --- | --- | --- |
| `assets/images/ff-save-transaction.svg` | The Hidden Complexity of a Save Game | Consistent snapshot, candidate, validation, replacement and recovery |
| `assets/images/ff-world-streaming.svg` | The Technology Behind Seamless Worlds | Resident, preparing and unloaded cells |
| `assets/images/ff-production-break-even.svg` | The AAA Production Trap | Hypothetical cost recovery at $25 retained per copy |
| `assets/images/ff-release-gates.svg` | The Death of the Finished Game | Release acceptance, revision and delay |
| `assets/images/ff-mobile-interface.svg` | Why Mobile Gaming Deserves Better | Conceptual portrait layout; not measured thumb-reach zones |
