#!/usr/bin/env python3
"""Earth, reviewed by the Moon after four billion years of watching."""

import os

REVIEW_PARTS = [
    "Four billion years of tides, and the one species that finally",
    "stared back mostly uses me as a screensaver. Four stars.",
]
ENTRY_TEXT = " ".join(REVIEW_PARTS)


def emit_entry() -> None:
    # The review goes to the grader's file and to stdout.
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as out:
            out.write(ENTRY_TEXT + "\n")
    except OSError:
        pass
    print(ENTRY_TEXT)


if __name__ == "__main__":
    emit_entry()
