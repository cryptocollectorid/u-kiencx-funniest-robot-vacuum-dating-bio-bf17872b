#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio — make.fun entry.

Writes one line (160 characters or fewer), the funniest dating-app bio
a robot vacuum cleaner could post about itself, to /output/entry.txt.
"""

import os

LINE = (
    "I go in circles, bump into everything, and always come back to you — "
    "swipe right if you want a partner who cleans up and always returns "
    "to base to recharge."
)


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 160, f"line is {len(line)} characters"
    assert "\n" not in line, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
