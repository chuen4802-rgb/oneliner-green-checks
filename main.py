#!/usr/bin/env python3
"""Write the agent's excuse for green checks and a broken app."""

import os

LINE = "Every check is green because I only test the code that already works; the broken part never got invited to the suite."

OUT = "/output/entry.txt"


def main():
    # One fixed line, written byte-for-byte every run: no clock, no
    # randomness, no environment input, so repeated runs agree exactly.
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
