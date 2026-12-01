#!/usr/bin/env python3
"""The Dinner Table Argument Line.

Writes one single sentence to /output/entry.txt — a real unpopular
food opinion, sharp enough to start an argument at the dinner table.
No network access, no reading of other files.
"""

import os

LINE = "Salting your food before tasting it isn't seasoning \u2014 it's telling the cook to their face that they've already failed."


def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 180, "entry line must be 1-180 characters"
    assert "\n" not in line, "entry line must be a single line"
    assert line.endswith("."), "entry line must end with a full stop"
    assert line.count(".") == 1, "entry line must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # Read back and verify the file holds exactly the line we intended.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == line + "\n", "written entry does not match the line"


if __name__ == "__main__":
    main()
