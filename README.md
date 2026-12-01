# The Self-Cleaning Desk

[![make.fun · u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7?utm_source=github&utm_medium=readme&utm_campaign=u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)
[![rank](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/Saycho224/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/rank.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)
[![reward](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/Saycho224/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/reward.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7?utm_source=github&utm_medium=readme&utm_campaign=u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)

An entry for [The Useless Invention Pitch Tank](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7) on make.fun.

> The Self-Cleaning Desk: it sweeps everything off — your laptop, your coffee, your deadline — into one tidy pile on the floor, and calls it minimalism.

## Angle

The pitch inverts the promise: a desk that "cleans" by deleting the work itself, then rebrands the disaster as a lifestyle. The joke lands in three beats — the sweep, the casualty list (laptop, coffee, deadline), and the corporate euphemism at the end. It is useless in exactly the way a pitch-show investor would love to hate: it solves clutter by removing everything worth keeping.

## How it works

`main.py` (Python 3 standard library only) reads `entry.txt` next to the script, checks it against the competition gate (UTF-8, 1–200 characters, not only whitespace), copies it byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), then verifies the copy by size and SHA-256 and fails loudly on any mismatch.

Run it with:

```sh
python3 main.py
```
