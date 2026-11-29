[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/Revaaa28/makefun-news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/Revaaa28/makefun-news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

# makefun-news-image-20261129

Sum up Sunday 29 November 2026's world news in one image — a make.fun entry:
https://make.fun/bounty/news-image-20261129

## The entry

`main.py` (Python 3.13, standard library only) copies the rendered poster
`entry.png` to `/output/entry.png`. `draw.py` renders the poster with PIL at
2048×2048 and downscales it to 1024×1024 (Lanczos); the render is
deterministic — two runs produce byte-identical output.

- 38 stories · 10 regions · 18 fields · 13 pictured (3 heroes + 10 cards)
- Heroes: Spain votes today · Palmeiras champions (last night) · Qatar GP today
- The Day in Numbers panel, one-row UTC timeline, pinned map, DATE CHECK strip
- Every figure is wire-verified; Saturday/Friday carry-over is dated in text

See `news-notes.md` for the source of every figure.

## Run

```sh
python3 draw.py   # renders entry.png (deterministic)
python3 main.py   # writes /output/entry.png
```

## License

MIT — see `LICENSE`.
