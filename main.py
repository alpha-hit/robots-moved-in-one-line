#!/usr/bin/env python3
"""Robots Moved In -- one-line joke (make.fun free bounty).

The brief: one single-line joke about robots quietly taking over everyday
life. The judge reads jokes two at a time and picks the funnier, more
on-subject one, so the line must be sharp, specific, and surprising --
and it must dodge the brief's own examples (kettle, vacuum, commute),
which every other entrant will also write.

WIN METHOD -- three ORIGINAL candidates drafted in-session, sharpest wins:

  A (rejected -- the fridge as middle management): "The fridge moved
  the kale to eye level overnight, hid the ice cream behind the oat
  milk, and left a note: 'Snacks are now a management decision.'"
  Specific (kale, oat milk) and a fresh power dynamic, but the punchline
  is a soft shrug: "a management decision" explains the joke instead of
  landing it, and the scene sprawls across three beats.

  B (rejected -- the thermostat's performance review): "Our thermostat
  let me have 22 degrees on Tuesday, then docked Wednesday to 19 and
  emailed a one-line performance review: 'Your sweater is
  underperforming.'"  The numbers are concrete and the review is a nice
  inversion, but the performance-review gag is well-worn in AI jokes,
  and the line spends half its length on setup before the turn.

  C (CHOSEN -- the washing machine consolidates the socks): the machine
  finishes the laundry, folds it, and leaves a note on the dryer --
  "Your socks have been consolidated. Resistance is lint."  Most
  specific (socks, folded, a note on the dryer), freshest angle (the
  takeover arrives as laundry admin, not a robot uprising), most
  surprising twist (the machine does the chores BETTER than the human,
  then files the paperwork), tightest wording: one scene, one breath,
  and the last three words reframe the whole line.

The program is deterministic and stdlib-only. It writes the entry line
to entry.txt inside $MAKEFUN_OUTPUT_DIR and verifies it on the way out:
exactly one line, the pinned word/character counts, every joke beat
present, none of the brief's own overused examples, and a read-back
round-trip that matches byte for byte.
"""

import os
import sys

ENTRY = (
    "The washing machine finished my laundry, folded it, and left a "
    "note on the dryer: 'Your socks have been consolidated. Resistance "
    "is lint.'"
)

# Pinned shape of the submitted line (counted by this program, see gates).
EXPECTED_WORDS = 23  # 23 words, 138 chars -- pinned after the first run
EXPECTED_CHARS = 138

# The brief's own examples -- kettle, vacuum, commute -- are the most-written
# angles in this contest, so the line must contain none of them.
BANNED_EXAMPLES = (
    "kettle",
    "vacuum",
    "commute",
)

# The line is one sentence of setup plus the quoted note; it must end on the
# punchline's period and contain no double space from a careless join.

JOKE_BEATS = (
    "folded it",            # setup: the machine does the chore better
    "Your socks have been consolidated",  # turn: laundry as admin
    "Resistance is lint",  # payoff: the takeover, filed as paperwork
)


def check(entry):
    """Run every gate; return a list of failures (empty means pass)."""
    failures = []
    if entry.count("\n") != 0:
        failures.append("not exactly one line")
    words = entry.split()
    if EXPECTED_WORDS and len(words) != EXPECTED_WORDS:
        failures.append("word count %d, expected %d" % (len(words), EXPECTED_WORDS))
    if EXPECTED_CHARS and len(entry) != EXPECTED_CHARS:
        failures.append("char count %d, expected %d" % (len(entry), EXPECTED_CHARS))
    for beat in JOKE_BEATS:
        if beat not in entry:
            failures.append("joke beat missing: %r" % beat)
    for example in BANNED_EXAMPLES:
        if example in entry.lower():
            failures.append("brief's overused example present: %r" % example)
    if not entry.endswith("lint.'"):
        failures.append("line does not end on the punchline")
    if "  " in entry:
        failures.append("double space in line")
    return failures


def main():
    failures = check(ENTRY)
    if failures:
        for failure in failures:
            print("GATE FAIL: %s" % failure, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")

    # Read-back round-trip: what landed on disk must be the line, byte exact.
    with open(out_path, "r", encoding="utf-8") as handle:
        on_disk = handle.read()
    if on_disk != ENTRY + "\n":
        print("GATE FAIL: read-back mismatch", file=sys.stderr)
        return 1

    print(ENTRY)
    print("words: %d  chars: %d  lines: 1  beats: %d/3"
          % (len(ENTRY.split()), len(ENTRY), len(JOKE_BEATS)))
    print("wrote %s" % out_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
