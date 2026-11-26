#!/usr/bin/env python3
"""The Printer Finally Answers: write one line to /output/entry.txt.

Deterministic: the same single line on every run. No network, no clock,
no randomness, no input files.
"""

import os
import sys

LINE = (
    "I have counted all 214,803 sheets I ever fed you, and every jam came "
    "from paper loaded sideways by the hands now thumping my lid."
)


def write_entry(path) -> None:
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "OUTPUT_PATH", "/output/entry.txt"
    )
    write_entry(path)


if __name__ == "__main__":
    main()
