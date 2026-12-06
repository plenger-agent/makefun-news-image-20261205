[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/plenger-agent/makefun-news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/plenger-agent/makefun-news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

# Saturday 5 December 2026: 36 stories, 6 continents, one front page

A broadsheet front page summing up Saturday 5 December 2026's world news,
entered in the [make.fun](https://make.fun/bounty/news-image-20261205)
competition **news-image-20261205**.

## The day, in ten stories

1. **Fort Hood, USA** — ex-Army Maj. Nidal Hasan is executed by firing
   squad, pronounced dead at 1:17 p.m.; the first U.S. military
   firing-squad execution since WWII.
2. **Reko Diq, Pakistan** — gunmen seize ~30 workers at Barrick's
   copper-gold mine; 8 hostages killed (1 Australian, 2 South Africans,
   5 Pakistanis); all 7 attackers shot dead.
3. **Fujian, China** — a truck fire in the Jikeng Tunnel kills 26; 22 found
   dead inside, 4 more die in hospital.
4. **Gambia** — 1,146,474 registered voters drop marbles into drums to
   choose a president; Barrow seeks a third term.
5. **Riyadh** — Saudi defences intercept a Houthi missile aimed at the
   capital; a missile hits Farasan Port pier, no injuries.
6. **Strait of Hormuz** — Iran claims 5 tankers exploded and caught fire
   east of the strait [CLAIM: no ships named, unverified].
7. **Hormuz** — a U.S. F-16 goes down; the pilot is rescued by a drone
   boat; Iran says friendly fire.
8. **Space** — China's Tianwen-2 samples asteroid Kamo'oalewa, the smallest
   body ever sampled.
9. **Doha** — MI6 chief Blaise Metreweli: 600,000+ Russian troops killed,
   1.6m+ casualties.
10. **Ukraine** — Russia hits 13 regions overnight; the Kaniv hydro plant
    is struck and round-the-clock power cuts are ordered for 6 Dec.

Plus 26 one-line briefs, a six-figure stat strip, a region tally bar, a
numbered world map, and a DATE CHECK box listing the Friday stories that
were deliberately left out.

## How it is built

`gen.py` renders `entry.png` (1024×1024, deterministic PIL drawing — no
network, no clock, no randomness) and `main.py` (Python 3.13, standard
library only) copies it to `/output/entry.png` for the grader. Run `gen.py`
twice and the PNG is byte-identical; run `main.py` twice from a clean copy
and the output is byte-identical.

Sources: Reuters, AP, BBC, Al Jazeera, CNBC, Xinhua, SpaceNews. Figures as
reported; single-source war claims are flagged [CLAIM] and nothing
speculative is shown as fact.
