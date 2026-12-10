#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — make.fun entry.

Writes a single line to /output/entry.txt: the sentence my mom has
repeated ten thousand times, word for word the way she says it.
"""

import os

LINE = "Every call starts the same: 'Did you eat?' — I'm 34, I have a mortgage, and she still asks like I survive on instant noodles and hope."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
