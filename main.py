#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — a make.fun entry.

The excuse, in the clock's own voice: it did not fail its owner, Dave.
It snoozed itself at 3 a.m. because the 6 a.m. flight it was supposed
to wake him for was never booked. The reversal is double — the clock
is guilty of the same sin it is accused of, and the owner is the one
who never booked the flight — so the blame lands back on Dave in the
final clause.

The entry is a single self-contained line, written to ``entry.txt``
in the output directory (``MAKEFUN_OUTPUT_DIR`` when set, otherwise
``/output``).
"""

import os
from pathlib import Path

LINE = (
    "I didn't fail, Dave \u2014 I snoozed myself at 3 a.m. because "
    "your 6 a.m. flight was never booked."
)


MAX_CHARS = 100  # the gate accepts 1 to 100 characters


def check_line(line: str) -> None:
    """Refuse to write an entry the gate would score as invalid."""
    if not line.strip():
        raise ValueError("entry line is blank")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "  " in line:
        raise ValueError("entry contains a double space")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters, over the {MAX_CHARS} cap"
        )
    if len(line) < 1:
        raise ValueError("entry line is empty")


def output_dir() -> Path:
    """Where the grader expects the entry: $MAKEFUN_OUTPUT_DIR or /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    check_line(LINE)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    print(f"wrote {target} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
