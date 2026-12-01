#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Entry for the make.fun competition
u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a.

The program writes one single sentence -- the apology a housecat gives
after knocking a full cup of coffee onto a keyboard, with no genuine
regret anywhere in it -- to /output/entry.txt.

Gate (from the competition rules): /output/entry.txt must be UTF-8 text
of 1 to 200 characters, not only white space.
"""

import os
import sys

ENTRY = (
    "Sorry I knocked your coffee all over the keyboard, but you left "
    "the cup on my warm spot, and the keys were overdue for a bath anyway."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    # The gate: 1-200 characters, not only white space, one sentence.
    if not 1 <= len(ENTRY) <= 200:
        print(f"entry is {len(ENTRY)} characters; gate needs 1-200", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Exactly one line, no trailing newline: the file is the sentence.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
