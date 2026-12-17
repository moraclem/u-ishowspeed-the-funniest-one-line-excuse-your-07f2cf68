#!/usr/bin/env python3
"""Write the umbrella's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "You borrowed me for 'five minutes' last Tuesday; my canopy has "
    "since covered four strangers, two dogs, and your cousin's whole wedding."
)


def main() -> None:
    line = LINE.strip()
    if not line or not 1 <= len(line) <= 280:
        raise ValueError("entry must be 1-280 non-whitespace characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
