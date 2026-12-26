#!/usr/bin/env python3
"""Three Little Dots Made Me Late for My Own Life"""

import os
import sys

TEXT = "He typed, stopped, and my bus left without me; three little dots had made me late for my own life."

CANDIDATE_PATHS = ["/output/entry.txt", "./output/entry.txt"]


def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("TEXT must be non-blank")
    if len(text) < 1 or len(text) > 140:
        raise ValueError(f"TEXT length {len(text)} out of range 1..140")


def write_entry(path: str) -> None:
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


def main() -> int:
    validate(TEXT)

    for path in CANDIDATE_PATHS:
        try:
            write_entry(path)
            print(f"wrote {len(TEXT)} chars -> {path}")
            return 0
        except (OSError, PermissionError):
            continue

    print("failed: could not write any output path", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
