# KDP production builds

The approved designs are Science A and Engineering A, both credited to Peter Brendan. Engineering's back uses the new Leonida-inspired neon waterfront. Both front illustrations are retained from the approved text-free masters.

Install Python 3.12, Java 21, Pandoc, Ghostscript and the system packages listed in `.github/workflows/build-kdp-books.yml`, then:

```sh
python -m pip install -r book-production/kdp/requirements.txt
python -m unittest discover -s book-production/kdp/tests -v
python book-production/kdp/run.py --book all
```

Use `--book Science` or `--book Engineering` for one title. `--snapshot` refreshes the checked-in `book-production/<title>/editions/kdp/` files after validation. CI writes downloadable artifacts and does not commit its output back to the branch.

## Outputs

| Book | Complete ZIP | Current print layout |
| --- | --- | --- |
| The Science of Play | `build/kdp/The-Science-of-Play-KDP-Production.zip` | 322 pages, 6 x 9 inches, colour and greyscale alternatives |
| Engineering the Impossible | `build/kdp/Engineering-the-Impossible-KDP-Production.zip` | 220 pages, 6 x 9 inches, black-and-white interior |

Each pack contains a reflowable EPUB with its colour cover embedded, a matching RGB marketing cover, print interior PDFs, CMYK paperback and case-laminate hardcover covers, upload instructions, source metadata, checksums and EPUBCheck results. Science includes the ten publication figures, live ebook captions and alt text. Its colour and greyscale print options have separate matching spine widths.

Page counts are read after typesetting. Paperback spines and hardcover case geometry are recalculated from the actual even page count and selected paper. The geometry tests compare the calculation with three downloaded official KDP templates in `references/`. The serif and cover fonts are bundled to keep layout stable across machines. Manuscripts outside KDP's supported hardcover page range fail rather than silently producing an invalid cover.

The runner preserves all 25 Science chapters, four parts, three interludes and 118 source-note definitions, and all 42 Engineering chapters, seven parts, six interludes and 152 source-note definitions. Engineering's three tables remain in the manuscript. Source hashes and counts are written into each pack. Existing illustrations originate in smaller generated images; export PPI includes mechanical enlargement and does not establish new native detail.

## GitHub Actions

**Build nonfiction KDP production packs** runs both books as independent matrix jobs only when you select **Actions → Build nonfiction KDP production packs → Run workflow**. Download `kdp-Science` and `kdp-Engineering` from the run's Artifacts section. Artifacts are retained for 14 days; run the workflow again to regenerate them.

The two former editorial-proof workflows are superseded by this production workflow. It uses read-only repository permissions, validates EPUBs with checksum-pinned EPUBCheck 5.4.0, verifies font embedding and cover dimensions, and checks that books remain outside the Pages deployment. No publishing to KDP, website publication, ISBN assignment or automatic merge is performed.

Fennick lives in `peterdsouza247/fennick-and-bramble`; its **Build Book One KDP editions** workflow produces its three formats. Keeping each workflow in its own source repository avoids cross-repository credentials.

Use the exact settings in each pack's `START-HERE.txt`. Review in Kindle Previewer and KDP Print Previewer, then inspect physical proofs before publication.
