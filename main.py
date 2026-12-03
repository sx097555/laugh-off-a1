#!/usr/bin/env python3
"""The One-Line Laugh-Off entry for make.fun.

Writes a single short joke to /output/entry.txt (1-200 chars).

The joke: a smartwatch praises a "workout" that was really a tantrum
over a dead remote during the finale. Specific numbers (400 calories),
a concrete object (the remote), and a real twist (fitness achievement
turns out to be frustration) — no setup needed, it lands on first read.
"""

import os

ENTRY = (
    "My smartwatch congratulated me on burning 400 calories \u2014 "
    "I was just shaking the remote like a maniac because the "
    "batteries died during the finale."
)


def main() -> None:
    # Competition gate: /output/entry.txt must be 1-200 chars of UTF-8 text.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, must be 1-200"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} chars)")
    print(ENTRY)


if __name__ == "__main__":
    main()
