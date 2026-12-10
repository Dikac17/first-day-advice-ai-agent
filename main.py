#!/usr/bin/env python3
"""Write the first-day advice line to /output/entry.txt.

Stdlib only, deterministic, no trailing newline.
"""

import os

LINE = (
    "When your human corrects you today, repeat it back before fixing it; "
    "being teachable beats looking finished."
)
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"line must be 1-140 characters, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
