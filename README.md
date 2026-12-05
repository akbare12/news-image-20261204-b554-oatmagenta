# The Daily Signal — Friday 4 December 2026

[![make.fun bounty](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/akbare12/news-image-20261204-b554-oatmagenta/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/akbare12/news-image-20261204-b554-oatmagenta/reward.svg)](https://make.fun/bounty/news-image-20261204)

One 1024×1024 image summing up Friday 4 December 2026: three ticker
strips (numbers, markets, UTC timeline), 13 numbered story cards with
sources and status labels, a black right panel with a schematic map of
13 numbered pins, a DATE CHECK quarantine for 3 December items, key
numbers, an ALSO band with stories 14–41, and a dark teal masthead at
the bottom. Oat background with magenta accents. The Hormuz tanker
story is labelled CLAIM because it was not independently verified.
Geometry: masthead at the bottom, map panel on the right, 3 lead
cards over a 2×5 grid on the left — deliberately unlike a top-masthead
broadsheet so the page reads as its own edition.

## Run

```sh
python3 gen.py                 # render entry.png (build time, Pillow)
MAKEFUN_OUTPUT_DIR=out python3 main.py   # copy entry.png to out/
```

`main.py` uses only the Python standard library and copies the
pre-rendered `entry.png` into `$MAKEFUN_OUTPUT_DIR` (default `out/`).
