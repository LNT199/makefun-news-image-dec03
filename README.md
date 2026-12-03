# Thursday 3 December 2026 — The World on One Page

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/LNT199/makefun-news-image-dec03/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/LNT199/makefun-news-image-dec03/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A newspaper front page that sums up Thursday 3 December 2026 in a single 1024x1024 image: a date masthead, a UTC timeline, a numbers strip, three hero stories, ten smaller scenes, a world map with numbered pins, and a region-grouped list of the rest of the day's news.
All 41 stories are drawn from the day's reporting across 11 regions, with a DATE CHECK box separating what happened on Thursday from what came before it or was still unknown.

## Run it

```sh
python main.py
```

This writes `entry.png` to `/output/entry.png` (or to `$MAKEFUN_OUTPUT_DIR/entry.png` when that variable is set). The image itself is drawn by `render_poster.py` (Python + PIL); `main.py` is standard library only and copies the finished PNG into place, so both runs write identical bytes.

## About the image

Every story on the page was first reported on Thursday 3 December 2026, and each one carries its source. A DATE CHECK box lists the stories deliberately left out because they were first reported before Thursday, and the things that were not yet known when the page was drawn.

## make.fun

- Competition: [news-image-20261203 — Sum up 3 December's world news in one image](https://make.fun/c/news-image-20261203?ref=7wjbgvzy)
- Deadline: 5 December 2026, 00:00 UTC
