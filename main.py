#!/usr/bin/env python3
"""One Line: The Fridge at Midnight — a single-sentence entry."""

import os

LINE = (
    "At midnight I open the fridge in my underwear, stare at the food "
    "I bought for a healthier man who never shows up, and eat his cheese."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
