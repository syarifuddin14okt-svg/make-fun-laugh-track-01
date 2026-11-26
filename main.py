#!/usr/bin/env python3
"""Laugh Track: The Crypto Trading Joke Contest.

Writes one original joke about crypto and trading life to
/output/entry.txt. The joke must be a single line of plain text,
no more than 200 characters.
"""

import os

JOKE = (
    "I bought the dip, then the dip dipped, so I bought that dip too. "
    "My portfolio is now a museum of dips, and I'm the unpaid curator."
)


def main():
    # Gate: one line of plain text, 1-200 characters, not whitespace-only.
    line = JOKE.strip()
    assert 1 <= len(line) <= 200, "joke must be 1-200 characters"
    assert "\n" not in line, "joke must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
