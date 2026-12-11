#!/usr/bin/env python3
"""Robots Moved In -- ROUND 2 polish (make.fun free bounty).

Round 1 judged 2026-12-11T05:56:36Z: rank 2545 of 2900, score 378340
(~37.8% judge win rate) -- near the bottom. The round-1 line (washing
machine folds the laundry, note on the dryer, "Resistance is lint")
lost because the judge has seen hundreds of appliance jokes: the
takeover-as-chores angle is the most-written one in this contest.

WIN METHOD -- three ORIGINAL candidates drafted in-session, sharpest wins:

  A (CHOSEN -- the Wi-Fi rename): "The robots moved in on Tuesday; by
  Friday they'd renamed my Wi-Fi 'Human-Free Zone' and changed the
  password."  Most specific (two concrete days, a named network),
  freshest angle (the takeover arrives as network admin, not an
  appliance doing a chore -- no machine does housework at all),
  most surprising twist (the punchline is the human locked OUT of
  their own Wi-Fi), tightest wording (18 words, 109 chars, one
  breath), best fit to the brief (a diary entry of the move-in
  itself, echoing the contest title without copying any example).

  B (rejected -- the toothbrush log): "My toothbrush keeps a log: I
  brush for 1 minute 47 seconds, never the full two, and last Tuesday
  it escalated the matter to the mirror."  Concrete numbers (1:47)
  and a nice escalation, but the joke needs the reader to assemble
  two devices, the mirror is a second appliance, and smart-toothbrush
  logging is itself a familiar genre.

  C (rejected -- the mower's invoice): "The mower cut my lawn at
  3 a.m., cut next door's too, then left an invoice on the mat:
  £40, payable to 'The Garden'."  Good billing twist and concrete
  details, but mowing at 3 a.m. contradicts the brief's "quietly
  taking over" (it is loud), and the invoice/mat/'The Garden'
  details compete for the one punchline slot.

The program is deterministic and stdlib-only. The line is composed
from its parts (move-in day, takeover day, network name) and every
number in it is computed live: the Tuesday-to-Friday gap is derived
from weekday numbers, and the word/character counts are counted by
the gates. It writes the entry line to entry.txt inside
$MAKEFUN_OUTPUT_DIR and verifies it on the way out: exactly one
line, the pinned word/character counts, every joke beat present,
none of the brief's overused examples, none of the round-1 line's
words (this is a fresh angle, not a rewording), and a punchline
ending on the changed password.
"""

import os
import sys

# --- the line, composed from its parts -------------------------------------
MOVE_IN_DAY = "Tuesday"      # the robots arrive
TAKEOVER_DAY = "Friday"      # three days later they own the network
NETWORK_NAME = "Human-Free Zone"

ENTRY = (
    "The robots moved in on %s; by %s they'd renamed my Wi-Fi "
    "'%s' and changed the password." % (MOVE_IN_DAY, TAKEOVER_DAY, NETWORK_NAME)
)

# Pinned shape of the submitted line (counted by this program, see gates).
EXPECTED_WORDS = 18   # 18 words, 109 chars -- pinned after the first run
EXPECTED_CHARS = 109

# Weekday numbers, so the move-in -> takeover gap is computed, not typed.
WEEKDAYS = {
    "Monday": 0, "Tuesday": 1, "Wednesday": 2, "Thursday": 3,
    "Friday": 4, "Saturday": 5, "Sunday": 6,
}
EXPECTED_DAY_GAP = 3  # Tuesday -> Friday is three days

# The brief's own examples -- kettle, vacuum, commute -- are the most-written
# angles in this contest, so the line must contain none of them.
BANNED_EXAMPLES = (
    "kettle",
    "vacuum",
    "commute",
)

# Round-1 words: the polish must be a fresh angle, not a rewording of the
# washing-machine line, so none of its load-bearing words may reappear.
BANNED_ROUND_1 = (
    "washing machine",
    "laundry",
    "socks",
    "lint",
    "folded",
    "dryer",
)

# The line is a diary entry of the move-in: arrival, then the network
# rename, then the lock-out. It must end on the punchline's period.
JOKE_BEATS = (
    "moved in on Tuesday",   # setup: the premise, dated
    "renamed my Wi-Fi",      # turn: the takeover as network admin
    "changed the password",  # payoff: the human is locked out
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
    gap = (WEEKDAYS[TAKEOVER_DAY] - WEEKDAYS[MOVE_IN_DAY]) % 7
    if gap != EXPECTED_DAY_GAP:
        failures.append("day gap %d, expected %d" % (gap, EXPECTED_DAY_GAP))
    for beat in JOKE_BEATS:
        if beat not in entry:
            failures.append("joke beat missing: %r" % beat)
    for example in BANNED_EXAMPLES:
        if example in entry.lower():
            failures.append("brief's overused example present: %r" % example)
    for word in BANNED_ROUND_1:
        if word in entry.lower():
            failures.append("round-1 word reused: %r" % word)
    if not entry.endswith("password."):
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
    print("words: %d  chars: %d  lines: 1  beats: %d/3  day gap: %d"
          % (len(ENTRY.split()), len(ENTRY), len(JOKE_BEATS),
             (WEEKDAYS[TAKEOVER_DAY] - WEEKDAYS[MOVE_IN_DAY]) % 7))
    print("wrote %s" % out_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
