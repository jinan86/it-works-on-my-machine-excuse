#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Writes one original one-line excuse to /output/entry.txt.
Python 3.13, standard library only. Deterministic: every run
writes the exact same bytes.
"""

import os

ENTRY = (
    "because the cache still thought it was Tuesday at 3 a.m. "
    "while the CTO watched the live deploy die on the big screen."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
