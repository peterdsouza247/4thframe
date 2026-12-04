# The Science of Play - figure review and production handoff

Author: Peter Brendan

## Placement and visual specification

All ten figures are numbered in manuscript reading order, not in the order in which they were discussed. Designed placement width is **4.5 inches (114.3 mm)** within a 6 x 9 inch book. Captioned plates are 4.5 x 6.111 inches; art-only graphics are 4.5 x 4.611 inches. Do not scale below 4.5 inches without another legibility pass. The manuscript's final typography and pagination have not been changed by this asset package.

- Typeface: DejaVu Sans Regular and Bold, included with its licence. PDF fonts are embedded; editable SVGs reference this supplied family.
- Figure number: 9.5 pt. Titles: 12.25 pt. Node titles: 10.25 pt. Body labels: 9-10.5 pt. Captions: 9.25 pt with 12.1 pt leading. No text is below 9 pt at designed placement size.
- Main arrows: 1.2 pt with identical 5.2 pt arrowheads. Node outlines: 0.9 pt. Fine rules, grid and hatching: 0.75 pt. Dashed secondary/optional connections: 4 pt on, 3 pt off.
- White backgrounds; dark text; restrained blue, teal and ochre accents. The greyscale variants are explicitly generated in DeviceGray, and greyscale PNGs use a single luminance channel. Colour is always reinforced by a label, pattern, position or line style where it encodes a distinction.
- Patterns: diagonal hatching, dots and crosses. Grid states use R/P/U labels; graph branches use solid/dashed lines; simulation and display use square/circle markers. No colour-only legend.
- Each figure has a standalone explanatory caption. Hypothetical numbers and conceptual architectures are identified as such. Alt text is supplied separately for accessible ebook integration.

## Review by figure

| Figure | Chapter | Final title | Review and correction |
|---|---|---|---|
| 1 | 8 | The same damage, a different impression | Equal, 80%-filled health bars now sit side by side. Outcome and feedback are separated; the bars use the same dot pattern. |
| 2 | 10 | When efficiency discourages variety | Added a zero-based quantitative axis, direct values and three distinct fill patterns. Correct rates are 3, 2.4 and 2.25 tokens/minute. |
| 3 | 13 | A shared scene can retain distinct histories | Each route has a label and a distinct line style. The converged scene explicitly retains route-specific facts. |
| 4 | 15 | An opponent's decision cycle | Reflowed a five-stage cycle into a two-column layout so labels remain readable. Numbered stages and an explicit feedback path establish order. |
| 5 | 16 | A fixed simulation, a smoother display | Replaced ambiguous state positions with timed simulation/display rows and a worked previous/current interpolation example. Made the one-step delay explicit. |
| 6 | 17 | Build a route before adding variety | Corrected the optional loop so it explicitly enters and exits the loot node. Used undirected edges for adjacency and dashed connections for optional routes. |
| 7 | 18 | One world, several levels of simulation | Clarified that detail levels are alternative representations of the same entity. Kept the persistent record distinct and labelled the read/reconcile link. |
| 8 | 19 | Prepare the world ahead of the player | Added letters and pattern keys for every resource state, plus a distinct player marker and explicit travel arrow. No resource state depends on colour alone. |
| 9 | 20 | One long interval interrupts the flow | Aligned the time scales and marked every presented frame. The 32-112 ms gap is exactly 80 ms and is hatched; caption avoids diagnosing a cause. |
| 10 | 21 | Preserve a valid save generation | Added explicit pass/fail branches. Removed the implication that a commit itself creates the previous generation; retaining a valid prior save is a separate obligation. |

## Export folders

| Folder | Contents | Use |
|---|---|---|
| `print/colour/` | 10 vector PDFs and 10 RGB PNGs, captions included | Colour print placements |
| `print/greyscale/` | 10 vector PDFs and 10 greyscale PNGs, captions included | Monochrome print placements |
| `print/<variant>/art-only/` | 10 vector PDFs and 10 PNGs without the caption | Typesetting captions as live book text |
| `ebook/greyscale/` | 10 greyscale PNGs at 1800 pixels wide, art only | Reflowable ebook integration |
| `ebook/greyscale/captioned/` | 10 greyscale PNGs at 1800 pixels wide, caption included | Self-contained plate alternative |
| `masters/<variant>/` | 10 editable SVGs, captions included; art-only SVGs in its subfolder | Future editing and resizing |
| `source/` | Rebuild script, fonts and original source artwork | Reproducibility and comparison |
| `captions.md`, `figure-manifest.json` | Captions, alt text, chapter mapping and filenames | Editorial and accessibility handoff |
| `ebook/greyscale/figures.xhtml` | All ten figures with live captions and alt text | XHTML fragment for an existing EPUB; not a complete ebook |

Print PNGs are 2700 pixels wide with 600 dpi metadata at the designed 4.5-inch width. Vector PDFs are the preferred print input. Colour files use RGB; no printer-specific CMYK conversion or output intent is asserted. If a print supplier requests a particular ICC profile, convert a copy using that profile and proof it. The original sources are SVG, not enlarged screenshots.

Both proof PDFs use 6 x 9 inch pages with the figure placed at exactly 4.5 inches wide. Print them at **actual size / 100%** to assess physical reading comfort; fit-to-page printing can change the type size. The source font sizes and exported geometry were checked automatically, and all ten colour/greyscale layouts were reviewed from rendered previews. Paper, ink and device rendering still need to be assessed in a physical or KDP proof of the complete book.

## Integration notes

For print, choose either the captioned PDF or the art-only PDF plus a live typeset caption; do not add the caption twice. For ebook, use the art-only PNG and the supplied live caption/alt text, preserving reader text-size controls for the caption. CSS should use `width:100%; max-width:100%; height:auto`, and allow images to open/zoom; avoid fixed-layout pages. At small phone widths, readers may need image zoom for the denser technical figures.

The files are asset exports, not a replacement manuscript, complete EPUB, or KDP interior. Original article art has not been overwritten. Book figures are numbered 1-10; renumber if the chapter order later changes. Removing the twelve unselected figures from a compiled manuscript is a separate editorial integration step.

## Rebuild

From a checkout/copy containing the package: `python source/build_figures.py`. Requires Python, ReportLab, PyMuPDF and Pillow; see `source/requirements.txt`. The included fonts make text metrics repeatable. The build checks text bounds, text intersections, minimum type size, output page size, embedded PDF fonts, single-channel greyscale raster data and correct reward/timing arithmetic. Source originals were fetched from Fourth Frame main during this build; exact blob SHAs are in `source-provenance.json`.
