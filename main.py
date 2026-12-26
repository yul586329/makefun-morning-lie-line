#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty: One Sentence: The Lie You Tell Yourself Every Morning."""

import os
from pathlib import Path

ENTRY = 'Today I will answer emails before they pile up, drink water like a person who owns a plant that is alive, and go to bed at ten instead of researching air fryers at midnight.'
LIMIT = 240


def validate(entry):
    if not entry or entry.strip() != entry:
        raise ValueError("entry must be non-empty without surrounding whitespace")
    if len(entry) > LIMIT:
        raise ValueError("entry exceeds the character limit")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one line")
    if sum(entry.count(m) for m in ".!?") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main():
    validate(ENTRY)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
