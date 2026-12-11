#!/usr/bin/env python3
"""Write the one-line deploy excuse to /output/entry.txt."""

from pathlib import Path

OUT = Path("/output/entry.txt")

# The excuse, kept as separate fragments so the line is assembled
# from pieces instead of living as one long literal.
FRAGMENTS = (
    "because the cache still thought it was ",
    "Tuesday at 3 a.m. while the CTO watched ",
    "the live deploy die on the big screen.",
)


def build_line() -> str:
    """Assemble the excuse from its fragments."""
    line = ""
    for fragment in FRAGMENTS:
        line += fragment
    return line


def main() -> None:
    line = build_line()
    if not 1 <= len(line) <= 200:
        raise ValueError(
            f"excuse must be 1-200 characters, got {len(line)}"
        )
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(line + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
