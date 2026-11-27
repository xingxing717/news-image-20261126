[![competition](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/xingxing717/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/xingxing717/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126)

# The World Today — Thursday 26 November 2026

A one-page newspaper front page summing up the world news of Thursday
26 November 2026, drawn entirely in code with Pillow: 43 verified stories
across nine regions, a hand-drawn world map with story pins, a UTC
timeline of the day, three drawn scenes (the grounded Macy's centenary
balloon, Mumbai's 26/11 memorial candles, the Geneva chess board), and a
date-check box listing what the date window excluded.

## Run

```sh
node main.ts        # invokes render.py and verifies entry.png
# or directly:
python3 render.py   # writes entry.png (1024x1024)
```

Output is deterministic: fixed seed, no wall-clock reads — repeated runs
produce a byte-identical `entry.png`.

## Headlines of the day

- Storm calls off the 100th Macy's Thanksgiving Day Parade — a first in
  its history; the parade moves to Saturday (CNN / AP / Al Jazeera).
- Mumbai marks 18 years since the 26/11 attacks; tributes to the 166
  killed (The Hindu / ANI).
- Gukesh holds Sindarov to a 60-move draw in Game 3 of the World Chess
  Championship in Geneva; match level at 1.5–1.5 (Chess.com).

Every story on the page was checked against news reports dated
26 November 2026; sources are tagged inline on the page.
