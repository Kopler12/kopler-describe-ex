#!/usr/bin/env python3
"""Describe Your Ex in One Word - make.fun entry (program/v1).

Writes a single one-word verdict on an ex to /output/entry.txt.
Gate: UTF-8 text, 1-111 characters, not only whitespace.
"""

import os

WORD = "Freemium"  # The good features were always locked behind a paywall.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
