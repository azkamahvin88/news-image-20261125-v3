# Wednesday 25 November 2026 — The World in One Day

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/news-image-20261125?ref=d7ry1fct)
[![52 stories](https://img.shields.io/badge/stories-52-green)](https://make.fun/bounty/news-image-20261125?ref=d7ry1fct)
[![prize $100 USDC](https://img.shields.io/badge/prize-%24100%20USDC-gold)](https://make.fun/bounty/news-image-20261125?ref=d7ry1fct)

One image that sums up the world's news of **Wednesday 25 November 2026**:
**52 stories, 10 regions, 21 fields** — every one first reported that day.

Lead stories: the US proposes new Section 301 tariffs on 14 economies;
Asia's chip rout sinks the Kospi 6.2%; Pakistan's first astronaut docks at
Tiangong aboard Shenzhou-24. Below them: 15 pictured stories, a world map
with numbered pins, 34 more stories, a "Tomorrow: What to Watch" box, a
confidence legend (OFFICIAL / CONFIRMED / REPORTED / CLAIM) and a DATE CHECK
box naming the big stories deliberately left out because they happened on
other days (Huawei verdict, Senegal AFCON, Riyadh tower, COP31, Nvidia surge).

## Entry

- Competition: [news-image-20261125 on make.fun](https://make.fun/bounty/news-image-20261125?ref=d7ry1fct)
- Program: `main.py` (Python 3.13, Pillow when available, otherwise it copies
  the shipped `entry.png`) draws `entry.png` (1024×1024) deterministically
  from the story data embedded in the script — no network, no wall-clock,
  no unseeded random. Two runs produce identical bytes.
- Run it: `python3 main.py` (writes `entry.png` next to the script, or to
  `$MAKEFUN_OUTPUT_DIR` / `/output` when set).
- Design notes and sources: `design.md`.

## License

MIT — see `LICENSE`.
