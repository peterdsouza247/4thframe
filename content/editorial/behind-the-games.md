# Behind the Games — editorial and publication handoff

Six original web articles, 8,301 approximate prose words and 32 numbered source notes. These are additional Fourth Frame articles, not extra chapters of The Science of Play. The collection is stacked on PR #53.

| Article | Search intent | Editorial distinction |
|---|---|---|
| The Best Nonfiction Books About Video Games | video game history books; books about making games | Seven recommendations grouped by reporting, history and memoir; disclosure of the author's own book |
| What Blood, Sweat, and Pixels Teaches Us About Making Games | Jason Schreier book lessons; game production | Independent practical analysis grounded in documented subjects, not a substitute for the book |
| Understanding the Human Cost of Video Game Development | game industry crunch; game developer layoffs | Workers' conditions and sustainable production, with survey limitations |
| Why Making a Video Game Is So Difficult | why game development is hard | Design uncertainty, interacting systems, content, real-time performance and testing |
| What Independent Developers Can Learn From AAA Studios | indie game production; studio workflows | Transferable production practices, concrete small-team examples |
| Game Development Books Every Aspiring Developer Should Read | game design and programming books for beginners | Eight books with original practice exercises and role-specific reading order |

Each draft includes a distinct title, description, deck, summary, tags, contents marker and related-story links. The two reading guides serve different audiences. No book cover art, licensed images, affiliate links, fabricated endorsements or first-person reading claims are included. Reuse existing CSS cover art. Source research is based on publisher and author records, public developer accounts and conference descriptions, GDC's November 2026 survey preview, IGDA and WHO/ILO research. The full books and conference recordings were not reviewed for this commission. Recheck links and dated survey claims before publication. The direct Nystrom author site could not be opened in the research tool; its book contents are corroborated by catalogue records.

The optional further_reading list in content/book/book.json allows the discovery builder to link each article to the book landing page only when that article and the 25 core companion essays are registered and present. No unpublished links are inserted. The book's 25-chapter manuscript remains unchanged. A regression test covers optional links and repeated generation. Source-level checks of all six drafts passed: unique slugs, metadata, related links, tags, contents markers and matched footnotes. Native Python tests and browser review remain pending; no generated website output is committed here.

## Publish using existing Actions workflow

Merge the editorial stack, including PR #53 and this PR, into main in order. PR #51's publication automation has already merged. First run Prepare publication PR with articles=programme if the original 25 essays are not yet published; review and merge that generated PR. Then run Prepare publication PR from main with the articles field set to the following comma-separated slugs (one line):

```
best-nonfiction-books-about-video-games,what-blood-sweat-and-pixels-teaches-us-about-making-games,understanding-the-human-cost-of-video-game-development,why-making-a-video-game-is-so-difficult,what-independent-developers-can-learn-from-aaa-studios,game-development-books-every-aspiring-developer-should-read
```

Use plan_only first if desired; then uncheck it to generate and open a publication PR. The existing workflow protects live article copy and regenerates search, metadata, sitemap and the bulk snapshot. Review the resulting PR and tests. Search phrases are editorial targets, not measured search volume or a promise of rankings. The six articles are not included in the original programme selector; use the explicit selection above.
