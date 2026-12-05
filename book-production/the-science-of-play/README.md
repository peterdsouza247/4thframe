# The Science of Play

Author: Peter Brendan.

The current production snapshot is in `editions/kdp/`. Open `editions/kdp/START-HERE.txt` for the exact ebook, paperback and hardcover upload pairs. Colour and greyscale print alternatives are included, with different cover spines. The current 6 x 9 inch interior is 322 pages.

The live manuscript remains assembled from `content/book/` and the approved companion chapters in `content/drafts/`. The publication build integrates the ten redesigned figures and preserves all prose, 25 chapters and 118 source-note definitions.

Build from the current checkout with:

```sh
python book-production/kdp/run.py --book Science
```

Add `--snapshot` to refresh the tracked snapshot after validation. The full ZIP is produced under `build/kdp/` and as the `kdp-Science` Actions artifact. See [the shared production guide](../kdp/README.md).
