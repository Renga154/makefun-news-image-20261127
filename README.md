[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) [![rank](https://make.fun/badge/news-image-20261127/Renga154/makefun-news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) [![reward](https://make.fun/badge/news-image-20261127/Renga154/makefun-news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

# THE WORLD TODAY

Friday 27 November 2026 · 42 stories · 9 regions · 20 fields

[Front page](entry.jpg)

`python3 main.py` validates the packaged JPEG and writes it to `/output/entry.png`.
For local runs, set `MAKEFUN_OUTPUT_DIR` to a writable directory.
`python3 main.py --rebuild` regenerates `build/front.svg` and checks that
the rebuilt JPEG matches the packaged image byte for byte before writing the output.

The story data is stored in `build/svg-data.json.gz` as UTF-8 JSON compressed
with a zero gzip timestamp. Run `python3 build/render-svg.py` to rebuild the
SVG, JPEG, and 300 px preview. The build uses Pillow,
FontTools, FFmpeg with librsvg, and the Noto Sans Display and Noto Serif
Display fonts. The entry program uses the Python standard library.
