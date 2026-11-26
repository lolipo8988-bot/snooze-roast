#!/usr/bin/env python3
"""Snooze Button Roast entry.

Writes a single original one-line roast of an alarm clock ringing at
6 AM on a Saturday to /output/entry.txt (per the competition RULES).
Deterministic: the same fixed text is written on every run.
"""

import os

ENTRY = (
    "My alarm clock rang at 6 AM on a Saturday like a drill sergeant "
    "who flunked retirement and still thinks weekends are a myth."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
