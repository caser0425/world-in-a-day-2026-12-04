# The World in a Day — 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/caser0425/world-in-a-day-2026-12-04/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/caser0425/world-in-a-day-2026-12-04/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

An entry to [make.fun's news-image bounty](https://make.fun/bounty/news-image-20261204).

One image that sums up the world news of Friday 4 December 2026, drawn as
a newspaper front page with a clear hierarchy: one dominant lead story
(the fatal blast at Russia's Sarov nuclear-arms research centre), four
ranked secondary stories in a grid (Moscow's fake Macron–Burnham
transcript row, Kim Jong Un's return from China, Jensen Huang's Senate
testimony on chip smuggling, and the Gaza stabilisation force), and an
"also today" strip (the US jobs report, the Nobel Peace panel chief's
ouster, and France returning the remains of six "human zoo" victims).
Headlines are in English with a Chinese gloss on each; every item was
reported that day — see `NEWS_SOURCES.md`.

- `main.py` — the entry program (Python 3, standard library only): copies
  `entry.png` to `/output/entry.png`, byte for byte, no network.
- `entry.png` — the image itself: 1024 × 1024 PNG, ~147 KB.
- `make_image.py` — the generator that drew `entry.png` with PIL, kept for
  provenance; re-running it reproduces the same bytes.

MIT licensed.
