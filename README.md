# The Alarm Clock's Funniest Excuse

[![make.fun · u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3.svg)](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)
[![rank](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/fouroneadoa/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/rank.svg)](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)
[![reward](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/fouroneadoa/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/reward.svg)](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)

Entry for the make.fun bounty
[The Alarm Clock's Funniest Excuse](https://make.fun/c/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)
($2, winner-take-all, deadline 19:50 Bangkok 03/12/2026).

## The entry

`main.py` (Python stdlib only) writes exactly one line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `$OUT_DIR`):

```
I rang at 7, you hit snooze 14 times, then blamed me. I quit - your 9 a.m. meeting can ring itself.
```

99 characters, a single line, ASCII, no trailing newline — under the
100-character gate in the kit's RULES.txt (verified by code, not by eye).

## Why this line

The clock speaks for itself, in the first person — it is the excuse,
not a description of one. Three concrete anchors (7, snooze 14 times,
9 a.m. meeting), five beats (rang / snoozed 14 times / blamed me /
I quit / the meeting rings itself), and the final clause reframes the
whole line: the clock quits and hands its one job to the meeting, so
the victim has to ring itself. The blame-shift ("then blamed me") is
the relatable core, and the punch lands on the first read. See
`CANDIDATES.md` for the four drafted lines and the duel that picked
this one.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # writes /tmp/out/entry.txt
```

Run twice and compare: both runs write byte-identical output.
