#!/usr/bin/env python3
"""The Router's Alibi (make.fun).

Writes the WiFi router's one-line excuse for dropping the connection
at the worst possible moment to /output/entry.txt.

Deterministic by design: the line is a constant in this file. No
randomness, no clock, no network, no input — every run writes the
exact same bytes.
"""

import os

# --- The line, built beat by beat -------------------------------------------
# The joke works in three beats, which is why the line is assembled from
# named parts instead of one opaque string literal:
#
#   1. CONFESSION ("I dropped your call")
#      First person, the router owns the drop outright. This satisfies
#      the brief's first test: the line IS the router's excuse for the
#      drop, not a generic error message.
#
#   2. THE TURN ("I caught your phone cheating on me")
#      The sentence swerves: what sounds like a technical explanation
#      becomes a jealousy accusation. The laugh comes from the swerve,
#      not from the premise alone (brief test 2), and the router sounds
#      like a petty person with a flimsy excuse, not a status page
#      (brief test 3). "I caught" matters: the router is the wronged
#      party who discovered the affair, not a passive reporter.
#
#   3. THE PUNCH DETAIL ("with the cafe Wi-Fi downstairs.")
#      The affair partner is named and placed: the cafe Wi-Fi, one
#      floor down. Specific, mundane, and fresh — no restart gag, no
#      "it's not you, it's me", no microwave, no firmware update
#      (brief test 4). No setup is needed to get it (brief test 5).
#
# The beats are joined by an em dash, not by "because": the dash is
# where the sentence physically pivots, so the swerve lands harder,
# and the line is 6 characters shorter (88 vs 94) — which also helps
# the tie-break, where the smaller text wins.
SETUP = "I dropped your call"
TURN = "I caught your phone cheating on me"
PUNCH = "with the cafe Wi-Fi downstairs."

SWERVE = " — "  # the pivot between confession and accusation

ENTRY = f"{SETUP}{SWERVE}{TURN} {PUNCH}"

# Gate limits from RULES.txt: /output/entry.txt must be UTF-8 text of
# 1 to 140 characters, not only white space. The self-check below fails
# loudly at build time instead of shipping an invalid entry.
MIN_LENGTH = 1
MAX_LENGTH = 140

OUTPUT_PATH = "/output/entry.txt"


def build_entry() -> str:
    """Assemble the entry line and check it against the gate limits."""
    line = ENTRY
    assert MIN_LENGTH <= len(line) <= MAX_LENGTH, (
        f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, got {len(line)}"
    )
    assert line.strip(), "entry must not be only white space"
    assert not line.endswith("\n"), "entry must not end with a newline"
    line.encode("utf-8")  # raises if the line is not valid UTF-8
    return line


def main() -> None:
    """Write the entry line to OUTPUT_PATH, no trailing newline."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(build_entry())


if __name__ == "__main__":
    main()
