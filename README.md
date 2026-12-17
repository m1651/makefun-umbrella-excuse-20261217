# The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain

An entry for the make.fun competition of the same name. The program writes
one funny line — the umbrella's own excuse for vanishing when it rained —
to `/output/entry.txt`, where the make.fun gate checks that it is a single
UTF-8 line of at most 280 characters before the judge ranks it.

## The line

> I didn't vanish; once you used my hooked handle to fish your keys out of a storm drain, I promoted myself to rescue equipment — and rescue equipment doesn't do unpaid rain shifts.

The joke turns on a concrete umbrella detail — the hooked handle — being
borrowed for an undignified rescue, after which the umbrella's vanity does
the rest: one heroic moment, and ordinary rain duty is beneath it.

## How to run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt`, creating the directory if
needed. For a local run somewhere else, set `ENTRY_OUTPUT`:

```sh
ENTRY_OUTPUT=./output/entry.txt python3 main.py
```

The program uses only the Python standard library. It assembles the line
from its comic beats, validates that it is a single non-empty line within
the 280-character limit, and only then writes it out.

## Badges

[![make.fun competition](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68)
[![make.fun rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68/m1651/makefun-umbrella-excuse-20261217/rank.svg)](https://make.fun/leaderboard)
[![make.fun reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68/m1651/makefun-umbrella-excuse-20261217/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68)
