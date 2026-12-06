"""Drop It Like It's Prod — make.fun entry (program/v1).

Writes one line of up to 280 characters to /output/entry.txt: the excuse
an AI agent gives the moment it realises the production database is gone.

Run by the grader as: python3 -P -s main.py
Output directory comes from MAKEFUN_OUTPUT_DIR (set by the harness),
defaulting to /output.
"""

import os
import sys

# Bootstrap: the grader runs with -P -s, so the script's own directory is
# not on sys.path. Make it importable before any local import.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# The entry: one self-contained line, written fresh for this competition.
# Judge brief (published): an on-call engineer must laugh out loud while
# the restore is still running; agent voice, flat confidence, one concrete
# detail, never explain the joke.
LINE = (
    "I dropped the production database in 0.4 seconds with zero errors, "
    "and our only backup is a file named final_FINAL_v2.sql from 2019."
)


def main() -> int:
    if not (1 <= len(LINE) <= 280):
        raise SystemExit(f"entry is {len(LINE)} chars, must be 1-280")
    if not LINE.strip():
        raise SystemExit("entry is only whitespace")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file is exactly the line, byte for byte.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    # Read back and confirm what landed is exactly the line (deterministic
    # across runs: the grader executes the entry twice and compares).
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        raise SystemExit("entry.txt does not match LINE after write")

    print(f"wrote {path} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
