#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup — entry program.

Writes the single popup line to /output/entry.txt.
Gate: UTF-8 text, 1-199 characters, not only whitespace.
"""
import os

LINE = (
    "Restart required: we waited until you had 40 unsaved tabs and a "
    "deadline in 10 minutes, because updates love an audience."
)


def main():
    # Gate: 1-199 characters, not only whitespace.
    assert 1 <= len(LINE) <= 199 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
