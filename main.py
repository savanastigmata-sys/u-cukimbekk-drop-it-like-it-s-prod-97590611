#!/usr/bin/env python3
"""Drop It Like It's Prod — one-line excuse for a vanished production database.

Writes a single 132-character excuse line to entry.txt inside the
directory named by MAKEFUN_OUTPUT_DIR.
"""

import os
import sys

LINE = "I dropped the production database in 0.4 seconds with zero errors, and our only backup is a file named final_FINAL_v2.sql from 2019."

MAX_CHARS = 280


def checked_line():
    """Return the entry line after enforcing the competition gate.

    The line must fit the 280-character limit and contain no control
    characters; anything else is a bug in the entry, not in the judge.
    """
    if len(LINE) > MAX_CHARS:
        raise ValueError("entry exceeds the 280-character gate")
    cleaned = "".join(ch for ch in LINE if ord(ch) >= 32)
    if cleaned != LINE:
        raise ValueError("entry contains control characters")
    return cleaned


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if not out_dir:
        sys.stderr.write("MAKEFUN_OUTPUT_DIR is not set\n")
        return 1
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(checked_line())
    return 0


if __name__ == "__main__":
    sys.exit(main())
