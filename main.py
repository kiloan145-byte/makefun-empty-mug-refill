#!/usr/bin/env python3
"""Holding Pens for Brenda — make.fun entry.

Bounty: Empty Mug, 3 PM: The Refill Text
https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd

Writes the mug's refill text (137 chars, gate 1-159) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os
import sys

LINE = (
    "3 PM. Brenda's mug got the refill, the laugh, and your good pen. "
    "I got dust. Fill me by 3:10, Daniel, or I hold pens for "
    "her—permanently."
)

MIN_CHARS = 1
MAX_CHARS = 159


def main() -> int:
    if not (MIN_CHARS <= len(LINE) <= MAX_CHARS):
        print(
            f"error: line is {len(LINE)} chars, must be {MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if "\n" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")

    print(f"wrote {len(LINE)} chars to {output_path}")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
