[![make.fun](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f.svg)](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f?utm_source=github&utm_medium=readme&utm_campaign=u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)
[![Rank](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/laithzz21/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/rank.svg)](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)
[![Reward](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/laithzz21/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/reward.svg)](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f?utm_source=github&utm_medium=readme&utm_campaign=u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)

# Tiny Robot Coffee Buddy

A tiny, warm, expressive robot buddy holding a cup of coffee —
drawn entirely with PIL in pure Python at authoring time (no
network, no external images, no randomness). 1024×1024 PNG,
306,257 bytes.

## What's in the picture

A mint-green tiny robot is the clear main subject, centred on a
warm cream-to-peach gradient with a soft golden glow behind it:

- **The robot:** rounded mint body and domed head, big glossy
  dark eyes with white highlights, rosy blush cheeks and a happy
  smile, a glowing amber antenna orb, bolt ears, a cream chest
  panel with a red heart, a belly light, and a warm red scarf
  with a fluttering tail.
- **The coffee:** its raised left hand holds a cream mug with a
  terracotta band, a visible handle, dark coffee with a latte
  heart, and two soft curls of steam rising from it.
- **The wave:** its other arm waves hello, with three little
  motion ticks above the hand.
- **The scene:** soft bokeh dots, gold sparkles, three coffee
  beans and a soft ground shadow — clean, bold shapes with warm
  brown outlines, readable at game-icon size.

## How it works

`main.py` paints the picture at 2x (2048×2048) and downscales with
LANCZOS for smooth anti-aliased edges, then saves it as an 8-bit
RGB PNG. Every coordinate, colour and steam wave is a fixed
constant, so the same run always produces the same bytes.

```sh
python3 main.py
```

Output location, in order: `--output-dir`, `$MAKEFUN_OUTPUT_DIR`,
`/output` (the make.fun harness), or the script's own directory.

## Author

Laith Mohammad Alzughel ([@laithzz21](https://github.com/laithzz21))
for the make.fun `u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f`
bounty ($2 pot, top 5 split, closes 1 December 2026).
