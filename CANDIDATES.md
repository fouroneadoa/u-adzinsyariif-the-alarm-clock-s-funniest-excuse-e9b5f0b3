# Drafts and duel — The Alarm Clock's Funniest Excuse

Cap (RULES.txt, verified by code): 1 line, 1–100 characters. All counts
below are `len()` in Python (characters) and `len(bytes)` (UTF-8 bytes).

## Drafts

| # | Line | Chars | Bytes | Verdict |
|---|------|-------|-------|---------|
| D1 | `I rang at 7, you hit snooze 14 times, then blamed me — I quit, your 9 a.m. meeting can ring itself.` | 99 | 101 | Valid, but the em dash costs 3 bytes; reworked as D1b |
| D1b | `I rang at 7, you hit snooze 14 times, then blamed me. I quit - your 9 a.m. meeting can ring itself.` | 99 | 99 | **WINNER** |
| D2 | `Your 6 a.m. alarm went off, I watched you snooze me 9 times, then you fired me for oversleeping.` | 96 | 96 | Valid, loses duel |
| D3 | `I screamed for 40 minutes at 6 a.m. — you slept through it, so I filed for unemployment at 7.` | 93 | 95 | Valid, loses duel |
| D3b | `I screamed for 40 minutes at 6 a.m. You slept through it, so I filed for unemployment at 7.` | 91 | 91 | Valid, loses duel |
| D4 | `I rang 47 times before 7 a.m. You called me broken, so I took the day off — enjoy your 11 a.m. wake-up.` | 103 | 105 | **OVER CAP — disqualified** |
| D4b | `I rang 47 times before 7, you called me broken, so I took the day off - enjoy waking up at 11.` | 94 | 94 | Valid, loses duel |
| D1c | `I rang at 7, you hit snooze 14 times, then blamed me, so I quit. Your 9 a.m. meeting can ring itself.` | 101 | 101 | **OVER CAP — disqualified** |
| D5 | `I rang at 6, you snoozed me 11 times, then blamed the clock. Fine - I quit. Ask your phone to wake you.` | 103 | 103 | **OVER CAP — disqualified** |

## Duel (judge criteria, in order)

1. **Is it the excuse itself, clock voice?** D1b, D3b, D4b are first-person
   clock throughout. D2 opens "Your 6 a.m. alarm went off" — third-person
   framing, weaker clock voice. D2 out on criterion 1.
2. **First-read twist:** D1b — "your 9 a.m. meeting can ring itself"
   reframes the whole premise (the meeting becomes the alarm). D3b —
   "filed for unemployment" is a strong absurd twist. D4b — "took the
   day off" is the most familiar version; "enjoy waking up at 11" is a
   good sting but the setup is a cliché. D4b out.
3. **Clock personality:** D1b "I quit" + sassy delegation; D3b "I screamed
   ... filed for unemployment" — both strong. D1b edges ahead: "then
   blamed me" adds blame-shift comedy, the relatable core of the bounty.
4. **Freshness:** D1b's meeting-rings-itself is the freshest take in the
   field; D3b's unemployment filing is fresh too, but its middle beat
   ("You slept through it") is flat, and its final clause is a
   consequence rather than a reframe of the premise.
5. **Beats/anchors (L-TW2-06):** D1b has 3 anchors (7, 14, 9 a.m.) and
   5 beats; D3b has 3 anchors (40 min, 6 a.m., 7) and 3 beats.

**Winner: D1b.** Duel is weak evidence only — D1b also stands alone on a
cold first read: clock quits, meeting rings itself.
