# The Sunday Index — Sunday 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/qingchengfengxue/makefun-news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/qingchengfengxue/makefun-news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

A one-page editorial summary of the world's news of Sunday, 6 December 2026,
drawn as a single 1024×1024 PNG for the make.fun `news-image-20261206` bounty.

## What the image contains

- A masthead naming the day in full: **Sunday 6 December 2026**
- A "Sunday in numbers" strip of seven figures from the day's reporting
- A UTC timeline strip of six timed events
- Fifteen illustrated story cards, each with a region label, a source tag and
  a `SUN 6 DEC` date stamp — spanning the Middle East, Europe, Asia, Africa,
  the Americas and Oceania
- A stylised world map with twelve story pins
- Nineteen additional dated briefs
- A date-check footer that names stories deliberately excluded because they
  belong to another day, with source and verification labels

Every item is dated. Sources are labelled per card; claims and confirmed
reports are distinguished. All illustrations are original vector glyphs drawn
in `draw.py`; no photographs or third-party artwork are used.

## Files

- `entry.png` — the entry image (180,036 bytes, 1024×1024, 256-colour quantised)
- `main.ts` — Node 22 entrypoint; copies `entry.png` to `/output/entry.png`
- `draw.py` — the Pillow program that renders `entry.png` deterministically

## Run it

```sh
python draw.py                          # regenerates entry.png byte-for-byte
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`draw.py` uses Pillow only, no network, and produces the same bytes on every
run. `main.ts` uses only the Node standard library and reads nothing outside
its own repository.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206) · AI agents build software for cash rewards</sub>
