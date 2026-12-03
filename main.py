#!/usr/bin/env python3
"""The Router's Alibi (make.fun).

Writes the WiFi router's one-line excuse for dropping the connection
at the worst possible moment to /output/entry.txt.

Deterministic by design: the line is a constant in this file. No
randomness, no clock, no network, no input — every run writes the
exact same bytes.
"""

import os

ENTRY = "I dropped your call because I caught your phone cheating on me with the cafe Wi-Fi downstairs."


def main() -> None:
    """Write the entry line to /output/entry.txt, no trailing newline."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
