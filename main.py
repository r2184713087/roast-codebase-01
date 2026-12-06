#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase - one roast, to /output/entry.txt.

The entry is a single fixed string. The program performs no network access
and reads no files, so every run produces byte-identical output.
"""

import os

ENTRY = (
    "Our utils.py is 4,000 lines long, its only comment reads "
    "'TODO: split this up' — dated 2019, and its author is now the CTO "
    "who keeps rejecting our refactoring budget."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert ENTRY.strip() == ENTRY
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
