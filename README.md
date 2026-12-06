# News front page — Saturday 5 December 2026

[![rank](https://make.fun/bounty/news-image-20261205/badge/rank.svg?repo=akbare12/news05-b355-repo)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/bounty/news-image-20261205/badge/reward.svg?repo=akbare12/news05-b355-repo)](https://make.fun/bounty/news-image-20261205)
[![bounty](https://make.fun/bounty/news-image-20261205/badge/bounty.svg?repo=akbare12/news05-b355-repo)](https://make.fun/bounty/news-image-20261205)

A single 1024x1024 illustrated front page for 5 December 2026: 31 numbered
stories, 13 pictured, plum masthead, gold ticker, seven KPI figures, three
hero stories (Gambia vote, Fort Hood scheduled execution, Kyiv/Kaniv barrage),
ten pictured cards, a dark ALSO panel (14-31), a pinned world map, a two-line
DATE CHECK and a legend footer.

Status labels are kept honest: Fort Hood is scheduled (not carried out), the
Hormuz F-16 cause and the Kaniv dam hit are CLAIM, and Bitcoin is shown as a
~$41-45k intraday range below $50k.

## Run

`python3 main.py` copies the pre-rendered `entry.png` into
`$MAKEFUN_OUTPUT_DIR` (stdlib only). `gen.py` re-renders the image with PIL.
Every number on the page matches its map pin or ALSO entry.
