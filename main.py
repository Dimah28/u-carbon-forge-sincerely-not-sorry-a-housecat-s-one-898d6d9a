#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology — entry program.

Writes one single sentence (137 characters): the apology a housecat gives
after knocking a full cup of coffee onto a keyboard, with no genuine regret
anywhere in it. Standard library only; no network access; deterministic —
the program writes the same bytes on every run.
"""

import os
import sys

ENTRY = "Sorry I knocked your coffee onto the keyboard \u2014 the cup was blocking my sunbeam, so I baptised your emails and I'm keeping the warm spot."


def validate_entry(text: str) -> None:
    """Fail loudly if the apology breaks the bounty gate (one sentence,
    1-200 characters, no newline) instead of writing a bad entry."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry is {len(text)} characters, must be 1-200")
    if "\n" in text or not text.strip():
        raise ValueError("entry must be a single non-blank line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> int:
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
