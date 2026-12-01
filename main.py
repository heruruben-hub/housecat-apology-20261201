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

# The apology, kept as named parts so each clause of the cat's excuse
# stays readable on its own. Joined in order, they form exactly one
# sentence: the "sorry" that is not sorry at all.
APOLOGY_PARTS = (
    "Sorry I knocked your coffee all over the keyboard,",
    "but you left the cup on my warm spot,",
    "and the keys were overdue for a bath anyway.",
)

OUTPUT_PATH = "/output/entry.txt"


def build_entry() -> str:
    """Assemble the one-line apology from its named parts."""
    return " ".join(APOLOGY_PARTS)


def write_entry(path: str, entry: str) -> None:
    """Write exactly one line to path: the sentence, no trailing newline."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)


def validate_entry(entry: str) -> str | None:
    """Check the competition gate; return an error message or None."""
    if not 1 <= len(entry) <= 200:
        return f"entry is {len(entry)} characters; gate needs 1-200"
    if not entry.strip():
        return "entry is only white space"
    if entry.count(".") != 1 or not entry.endswith("."):
        return "entry must be exactly one sentence"
    return None


def main() -> int:
    entry = build_entry()

    # The gate: 1-200 characters, not only white space, one sentence.
    error = validate_entry(entry)
    if error is not None:
        print(error, file=sys.stderr)
        return 1

    write_entry(OUTPUT_PATH, entry)
    print(f"wrote {len(entry)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
