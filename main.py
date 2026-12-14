#!/usr/bin/env python3
"""A dying battery delivers its verdict in a single sentence."""

import os
from pathlib import Path

# The battery is not angry about the burrito. It is angry about the
# geography: eleven minutes of live tracking, performed from a couch
# that sits two feet from the charger it never met.
LINE = (
    "I'm at 3% because you spent eleven minutes tracking your burrito "
    "from a couch two feet from my charger."
)


MAX_WORDS = 25
MAX_CHARS = 200


def verdict(text):
    """Hold the line to the brief: one sentence, <=25 words, 1-200 chars."""
    if not text.strip():
        raise ValueError("the battery has nothing to say")
    if "\n" in text or "\r" in text:
        raise ValueError("one line only")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("exactly one sentence")
    words = len(text.split())
    if words > MAX_WORDS:
        raise ValueError(f"{words} words; the brief allows {MAX_WORDS}")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"{len(text)} characters; the gate allows 1-{MAX_CHARS}")
    return text


def main():
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(verdict(LINE), encoding="utf-8")


if __name__ == "__main__":
    main()
