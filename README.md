[![make.fun · u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![make.fun rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/thanhvu261090/makefun-u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/leaderboard)
[![make.fun reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/thanhvu261090/makefun-u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

# The 3-Minute Barista Cold Brew Concentrate Formula

A tiny Python program that writes one crisp home cold brew concentrate recipe (180 characters) to `entry.txt`, built for the make.fun bounty of the same name.

The recipe gives exact grams and ratio (100g coffee to 500g water, 1:5), a sea-salt grind cue, a 16-hour room-temperature steep, a gentle-strain secret that keeps bitterness out, and a 1:1 dilution over ice.

## Run

```bash
python3 main.py
```

By default the program writes to `/output/entry.txt` and prints the recipe. Set `MAKEFUN_OUTPUT_DIR` to write elsewhere:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

No dependencies beyond the Python standard library — just `os` for the output path.

## Entry

> 100g coarse coffee (sea-salt grind) + 500g cold water (1:5) in jar; stir, cover, steep 16h room temp. Strain gently, never squeeze grounds (bitter). Dilute 1:1 water/milk over ice.
