#!/usr/bin/env python3
"""Entry program: writes its text to /output/entry.txt and prints it."""

import os

TEXT = 'Four billion years of tides, and the one species that finally stared back mostly uses me as a screensaver. Four stars.'


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
