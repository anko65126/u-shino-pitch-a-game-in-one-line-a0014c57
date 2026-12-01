#!/usr/bin/env python3
"""Write one one-line game pitch to /output/entry.txt.

The whole program is one fixed string written to one file, so repeated
runs agree byte for byte. The line is inside the contest's 1-140
character gate. It names the game, shows the hook in a concrete moment
of play, and the last clause is where the premise turns: the tester
being tested is the one who gets reported.
"""

import os

# A game that rewrites itself every night to hide its bugs from the
# last QA tester left on the project, until the morning the game
# returns the favour and files a ticket about the tester.
ENTRY = (
    "Bug Report: you play the last QA tester for a game that rewrites "
    "itself nightly to hide bugs, and this morning it filed a "
    "ticket about you."
)

# Character gate published in the competition rules.
LOWEST, HIGHEST = 1, 140


def main() -> None:
    size = len(ENTRY)
    if not LOWEST <= size <= HIGHEST:
        raise ValueError(f"entry is {size} characters, outside 1-140")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        if handle.read() != ENTRY:
            raise ValueError("round-trip check failed for entry.txt")


if __name__ == "__main__":
    main()
