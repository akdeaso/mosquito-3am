# Strike Two at the Bedside Lamp

[![make.fun · u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46.svg)](https://make.fun/bounty/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46)
[![rank](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/akdeaso/strike-two-at-the-bedside-lamp/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46)
[![reward](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/akdeaso/strike-two-at-the-bedside-lamp/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46)

This is an entry for the make.fun bounty
[The Mosquito That Found You at 3 A.M.: One Line](https://make.fun/bounty/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46).

## The line

> 3:04, bedside lamp: you slapped her pillow at my buzz; I bit your knuckle, she said, 'Strike two.'

## Why it works

The mosquito narrates, and every clause pins the scene down. "3:04" is a
real clock reading rather than a vague "3 A.M.", and the bedside lamp puts
us in the room with the light just switched on. The swing misses and lands
on her pillow, so the bite goes somewhere odd and specific: the knuckle of
the hand that missed. The last beat belongs to the partner, half awake and
keeping score: "Strike two" means this has happened before, and the night
is far from over. All of that fits in 98 characters.

## Run it

Needs Python 3, standard library only.

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py
```

The program checks the line first (1–100 characters, one line, plain ASCII,
no stray whitespace, anchors `3:04`, `bedside lamp` and `knuckle` present)
and exits with an error if any check fails. It then prints the line and
writes it to `entry.txt` in `MAKEFUN_OUTPUT_DIR`, or in `/output` if that
variable is not set.
