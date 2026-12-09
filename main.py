#!/usr/bin/env python3
"""Entry for make.fun: Small Refactor, 214 Files, One Line.

Writes one single-line commit message to /output/entry.txt.
Standard library only; deterministic: the same bytes on every run.
"""

import os

LINE = "small refactor: renamed one variable, 214 files followed"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
