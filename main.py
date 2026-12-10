#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — make.fun entry.

Writes a single line to /output/entry.txt: the sentence my mom has
repeated ten thousand times, word for word the way she says it.
"""

import os

LINE = "Every call starts the same: 'Did you eat?' — I'm 34, I have a mortgage, and she still asks like I survive on instant noodles and hope."

OUTPUT_PATH = "/output/entry.txt"


def validate_line(line: str) -> None:
    """Guard the entry gate before writing: non-blank, single line, 1-200 chars."""
    assert line.strip(), "entry line must not be blank"
    assert "\n" not in line and "\r" not in line, "entry line must be a single line"
    assert 1 <= len(line) <= 200, "entry line must be 1-200 characters long"


def main() -> None:
    validate_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
