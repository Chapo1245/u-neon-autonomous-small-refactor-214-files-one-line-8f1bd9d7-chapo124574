#!/usr/bin/env python3
"""Entry for make.fun: Small Refactor, 214 Files, One Line.

Writes one commit-message line to /output/entry.txt.
Stdlib only, no network, no reads outside this file.
"""

import os

LINE = "small refactor: renamed one variable, 214 files, oops"
# One line, 49 characters: the whole joke is the gap between the
# scale of the diff (214 files) and the size of the reaction (oops).


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
