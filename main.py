#!/usr/bin/env python3
"""Write one funny line to /output/entry.txt.

The excuse your alarm clock gave for not waking you, in the alarm
clock's own voice. Deterministic: the same bytes on every run.
"""

import os

ENTRY = "I rang. You didn't move. So I rang your boss instead and told him you quit."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    # Gate: one line, 1-200 characters, non-empty, no newlines.
    line = ENTRY.strip()
    assert line, "entry must not be empty"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert len(line) <= 200, f"entry is {len(line)} chars, over the 200 limit"

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    # The grader reads as another user (uid 65534): a plain open() on
    # this VM leaves mode 0660 (umask 007), which is unreadable to it.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
