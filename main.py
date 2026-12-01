#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line.

Writes a single pitch line to /output/entry.txt.
Standard library only, deterministic.
"""

import os

LINE = "Buy this ice: it's so clear you'll finally catch the neighbor stealing your pebbles."

# The gate requires 1-199 characters; fail loudly instead of shipping a bad line.
assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} characters"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
