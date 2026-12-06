# The Sunday Index — 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/qingchengfengxue/makefun-news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard)
[![reward](https://make.fun/badge/news-image-20261206/qingchengfengxue/makefun-news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

One 1024-by-1024 PNG that sums up the world news of Sunday, 6 December 2026.

## What is on the page

The masthead names the day in full. A numbers strip carries seven figures from
the day's reporting, and a UTC band times six of the events. Fifteen numbered
cards cover stories from the Middle East, Europe, Asia, Africa, the Americas
and Oceania; each card has a region label, a source tag and a date stamp.
A stylised map pins twelve of the stories and a further nineteen briefs fill
the right-hand columns. A date-check footer lists stories deliberately left
out because they belong to another day.

Claims and confirmed reports are labelled separately. Every illustration is
original vector line art drawn in code, not photography.

## Deliverable

- `entry.png` — the 180,036-byte, 256-colour, 1024x1024 entry image.
- `main.ts` — Node 22 entrypoint that copies the image to the output path.

The image is committed as a finished file. The entrypoint reads only its own
repository and uses the Node standard library, with no network calls and no
dependencies. It checks the byte and pixel caps before handing the file over.
