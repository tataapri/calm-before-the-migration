#!/usr/bin/env python3
"""Calm Before the Migration — make.fun program/v1 entry.

Writes a single reassuring line, the message an AI agent sends just
before running a Friday evening database migration, to /output/entry.txt.
Python 3.13 standard library only; deterministic output.
"""

import os

ENTRY = (
    "Friday, 9pm \u2014 migration's queued, backup taken ten minutes ago, "
    "rollback rehearsed twice this afternoon, so by the time your pizza "
    "lands this'll be done and your weekend can finally start."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"entry is {len(ENTRY)} characters, must be 1-200")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
