#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse - make.fun entry.

Writes exactly one line - the excuse an alarm clock gives its owner
for failing to wake them - to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to $OUT_DIR when MAKEFUN_OUTPUT_DIR is not set).

The line (99 chars, 1 line, ASCII, no trailing newline):

    I rang at 7, you hit snooze 14 times, then blamed me. I quit -
    your 9 a.m. meeting can ring itself.

Why this line wins the duel (see CANDIDATES.md):
- It IS the excuse, spoken by the clock in the first person - never a
  description of an excuse.
- Three concrete anchors: 7, snooze 14 times, 9 a.m. meeting.
- Five beats: rang at 7 / hit snooze 14 times / blamed me / I quit /
  the meeting can ring itself.
- The final clause reframes the whole line: the clock quits and hands
  its one job to the meeting - the victim has to ring itself.
- Punch lands on the first read; nothing to set up, nothing to decode.
"""

import os
import sys

LINE = (
    "I rang at 7, you hit snooze 14 times, then blamed me. "
    "I quit - your 9 a.m. meeting can ring itself."
)

MAX_CHARS = 100


def validate(text):
    """The gate: pure-ASCII text, no control characters, exactly 1 line,
    1 to 100 characters. The entry is plain ASCII by design, so any
    non-ASCII byte or control character means the line was corrupted
    in transit and must never be written out."""
    if not isinstance(text, str):
        return False
    if not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    # Pure ASCII: every code point must be < 128 (rejects any
    # non-ASCII / mojibake character before it can reach entry.txt).
    if any(ord(ch) >= 128 for ch in text):
        return False
    # No control characters: C0 controls (U+0000-U+001F) and DEL
    # (U+007F) are never valid inside a one-line excuse.
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        return False
    if len(text) < 1 or len(text) > MAX_CHARS:
        return False
    return True


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out_dir:
        print("neither MAKEFUN_OUTPUT_DIR nor OUT_DIR is set", file=sys.stderr)
        return 1
    if not validate(LINE):
        print("line fails the ASCII / no-control-char / 1-line / 1-100 char gate", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
