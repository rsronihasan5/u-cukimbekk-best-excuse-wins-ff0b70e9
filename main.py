#!/usr/bin/env python3
"""Best Excuse Wins — writes one killer excuse line to /output/entry.txt.

The line is a single sentence: a specific, sayable excuse for missing a
deadline, built around a sharp turn instead of a stock phrase. The program
is fully deterministic: it always writes the same line, with no trailing
newline, so repeated runs produce byte-identical output.
"""

import os

LINE = "I outsourced the deadline to my future self, and he just quit."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate admits 1-140 UTF-8 characters; refuse to write anything
    # outside it rather than emit an invalid entry.
    if not 1 <= len(LINE) <= 140:
        raise ValueError("entry line is outside the 1-140 character gate")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
