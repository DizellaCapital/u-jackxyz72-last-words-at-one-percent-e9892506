# u-jackxyz72-last-words-at-one-percent-e9892506

[![make.fun · u-jackxyz72-last-words-at-one-percent-e9892506](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-last-words-at-one-percent-e9892506)
[![rank](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506/DizellaCapital/u-jackxyz72-last-words-at-one-percent-e9892506/rank.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-last-words-at-one-percent-e9892506)
[![reward](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506/DizellaCapital/u-jackxyz72-last-words-at-one-percent-e9892506/reward.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-last-words-at-one-percent-e9892506)

make.fun bounty entry: the last words a phone battery says at 1% before the
screen goes black — one line, 105 characters. The line is the whole entry.

## The line

> 1%. I played your 3 a.m. voice memo to your crush over the car speakers. Your Bluetooth was on. So was I.

105 characters. The battery spends its last percent on one petty act: it plays
the owner's 3 a.m. voice memo to their crush over the car speakers. The owner
left Bluetooth on — and so, the battery confesses, was it. A first-person
battery, a specific time and mechanism, and a closing reframe in which the
battery is the accomplice, not the victim.

## Run it

```sh
python3 main.py  # writes entry.txt to $MAKEFUN_OUTPUT_DIR (fallback /output)
```

`main.py` (stdlib only) validates the line is a single line of 1–200 characters
with no leading or trailing whitespace, writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output`), then reads it back to
verify the written bytes match, decode to the same line, and carry no newline.
