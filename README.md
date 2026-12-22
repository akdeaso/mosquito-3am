# Strike Two at the Bedside Lamp

[![make.fun · u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46.svg)](https://make.fun/bounty/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46)
[![rank](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/akdeaso/strike-two-at-the-bedside-lamp/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46)
[![reward](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/akdeaso/strike-two-at-the-bedside-lamp/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46)

Entry for the make.fun bounty
[The Mosquito That Found You at 3 A.M.: One Line](https://make.fun/bounty/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46).

## The line

> 3:04, bedside lamp: you slapped her pillow at my buzz; I bit your knuckle, she said, 'Strike two.'

98 characters, inside the competition gate of 1-100 characters.

## Why it works

The judge brief asks for three named things, and the line spends its first
words on two of them: an exact clock reading, 3:04, and a concrete room
detail, the bedside lamp that just came on. The third, the bite spot, is
a knuckle -- specific, slightly absurd, and far from the ankle every
other mosquito in the field is reviewing.

Between those anchors sits the one-second ritual everyone knows: a buzz
near the ear, a blind slap, and the slap landing on a partner's pillow
instead of the mosquito. The mosquito is not a passive observer of that
ritual; it caused it ("at my buzz"), then calmly finished its own work
("I bit your knuckle") while the human was busy being caught.

The turn is the partner's verdict. "Strike two." does three jobs in two
words: it proves this is not the first night, it shows the partner awake
and keeping score, and it leaves a third strike hanging over the rest of
the night. The mosquito reports the score without a flicker of concern,
which is the voice the brief asks for -- smug, unbothered, still in the
room.

## Run it

Requires Python 3, standard library only.

```bash
python3 main.py
```

By default the entry is written to `/output/entry.txt`. Set
`MAKEFUN_OUTPUT_DIR` to write somewhere else:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/mosquito-out python3 main.py
cat /tmp/mosquito-out/entry.txt
```

## How it works

`main.py` keeps the line as three constants, `SCENE` (time, room detail,
the misaimed slap), `BITE` (the mosquito's own act and bite spot), and
`VERDICT` (the partner's quoted score), joins them in `render()`, and
validates the combined string before writing: length within the 1-100
character gate, a single line, no tabs, plain ASCII, no leading or
trailing whitespace, no double spaces, and all three required anchors
(the time, the bedside lamp, the knuckle) still present. The file is
written atomically via a temporary file in the same directory followed
by a rename, so a reader never sees a half-written entry.
