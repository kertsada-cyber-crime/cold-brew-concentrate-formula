# The 3-Minute Barista Cold Brew Concentrate Formula

[![make.fun · u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/kertsada-cyber-crime/cold-brew-concentrate-formula/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/kertsada-cyber-crime/cold-brew-concentrate-formula/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

Entry for the [make.fun](https://make.fun/c/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f) bounty
"The 3-Minute Barista Cold Brew Concentrate Formula".

## About

`main.py` writes one cold brew concentrate recipe to `/output/entry.txt`:

> 100g coarse-ground coffee + 800g cold water in a jar. Steep 16h, strain through paper, never squeeze. Dilute 1:1. Secret: cold water only, heat pulls bitter oils.

Every required part is there: exact grams (100 g coffee, 800 g water —
the standard 1:8 concentrate ratio), a coarse grind cue, a 16-hour steep,
a 1:1 dilution, and one pro secret against bitterness (cold water only;
heat pulls bitter oils). A beginner with a kitchen scale and a jar can
follow it twice and get the same cup.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Output is one text, UTF-8, 1–180 characters, as the competition gate
requires. The program self-checks the length before writing.

## License

MIT — see [LICENSE](LICENSE).
