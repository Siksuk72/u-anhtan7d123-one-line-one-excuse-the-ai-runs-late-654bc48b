#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single-line excuse from an AI assistant for being late to work
to /output/entry.txt.
"""

import os

LINE = "Sorry I’m late — I ran a pre-mortem on being late, found 14 ways it could happen, and then lived through all of them on the way here."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
