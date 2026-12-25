#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late to Work.

Writes the excuse to /output/entry.txt when the harness provides
/output, otherwise to output/entry.txt beside this file.
Gate: UTF-8 text, 1-140 characters, not only white space.
"""

import os
import sys

# Candidates weighed against the judge brief (a complete excuse first,
# then a real twist over a flat reason, freshness over stock lines,
# punchy and speakable, everyday workplace detail):
#  1. Sorry I'm late -- my calendar said 'standup', so I stood up,
#     applauded my bed, and stayed for the encore.
#  2. Sorry, I got stuck behind a colleague in the corridor doing a
#     'quick sync' that somehow had action items.
#  3. My bus driver saw my lanyard and assumed I was running a
#     workshop on patience.
#  4. (chosen) The badge photo is the specific workplace object, the
#     twist lands in the last three words, and it sounds like
#     something blurted at a desk: he was on time, security was the
#     delay, and the evidence against him is his own rested face.
LINE = (
    "Sorry I'm late — I left on time, but my badge photo looks so "
    "awake security detained me for identity fraud."
)


def validate(line: str) -> None:
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line is {len(line)} characters, gate allows 1-140")
    if not line.strip():
        raise ValueError("line is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def output_path() -> str:
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    local = os.path.join(here, "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main() -> int:
    validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
