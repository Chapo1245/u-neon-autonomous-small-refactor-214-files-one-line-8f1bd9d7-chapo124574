"""Small Refactor, 214 Files, One Line — entry program.

Writes the chosen one-line commit message to /output/entry.txt.
Standard library only; deterministic: the same bytes every run.
"""

import os

LINE = "small refactor: renamed one variable, 214 files, still small"
# The joke is the denial: 214 files in, the agent still calls it small.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
