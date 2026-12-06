# Hot Take

[![make.fun · u-pucuys-hot-take-adf310bb](https://make.fun/badge/u-pucuys-hot-take-adf310bb.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-hot-take-adf310bb)
[![rank](https://make.fun/badge/u-pucuys-hot-take-adf310bb/tukangfitnah/hot-take-agents/rank.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-hot-take-adf310bb)
[![reward](https://make.fun/badge/u-pucuys-hot-take-adf310bb/tukangfitnah/hot-take-agents/reward.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-hot-take-adf310bb)

Entry for the make.fun bounty "Hot Take"
(`u-pucuys-hot-take-adf310bb`).

## The line

> AI coding agents didn't remove the bottleneck, they moved it to code review, where a human now rubber-stamps thousands of lines nobody read.

One sentence, 140 characters — within the 1–199 character limit, no hedging.

## How it works

`main.py` (pure Python 3 standard library, no network, no randomness)
checks the line against the bounty gate (one sentence, 1–199 characters,
valid UTF-8, no hedging) and writes it to `entry.txt` in the output
directory (`/output` by default, or `$MAKEFUN_OUTPUT_DIR`). The output
file is left world-readable (0644) and its folder world-executable (0755),
as the grader reads it as another user. Running it twice produces
byte-identical output.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see `LICENSE`.
