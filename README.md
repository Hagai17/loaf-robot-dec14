# Loaf Achieved: A Flour-Dusted Robot's First Sourdough

[![make.fun bounty](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)
[![make.fun rank](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/Hagai17/loaf-robot-dec14/rank.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)
[![make.fun reward](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/Hagai17/loaf-robot-dec14/reward.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)

A tiny, earnest kitchen robot has clearly lost a fight with a bag of flour —
apron and face dusted white, one glowing amber eye squinting with pride —
and hoists its first sourdough overhead on a wooden board. The loaf is
hilariously lopsided, sagging and leaning like it might slide right off,
steam still curling off the crust. The tipped flour bag, the spill across
the counter, and the warm, uncluttered kitchen land the joke at a glance:
charm first, comedy second, clarity always.

## How it works

- `generate_art.py` draws the picture from scratch with Pillow at 2x
  supersampling (fixed seed, fully deterministic) and saves `loaf.png`
  at 1024x1024.
- `main.py` sanity-checks the asset (PNG signature, at most 1 MiB) and
  atomically writes it to `/output/entry.png`.

Run it with:

```sh
python3 main.py
```
