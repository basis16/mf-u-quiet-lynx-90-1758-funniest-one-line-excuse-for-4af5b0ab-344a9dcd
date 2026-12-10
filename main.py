#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late (make.fun entry).

Writes a single original excuse line to /output/entry.txt.
Standard library only; no network, no external dependencies.
"""

import os

EXCUSE = (
    "Sorry, my excuse for being late was running late too, "
    "so I had to wait for it."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Return the line if it passes the gate, else raise."""
    line = line.strip()
    if not line:
        raise ValueError("excuse line must not be empty or only whitespace")
    if len(line) > 200:
        raise ValueError(f"excuse line is {len(line)} chars, over the 200 limit")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse line must be a single line")
    return line


def main() -> None:
    line = validate(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
