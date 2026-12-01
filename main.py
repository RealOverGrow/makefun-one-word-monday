#!/usr/bin/env python3
"""One word for Monday.

Writes a single word to /output/entry.txt.
"""

import os

WORD = "Unpaused."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)
    print(WORD)


if __name__ == "__main__":
    main()
