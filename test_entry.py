#!/usr/bin/env python3
"""Local test: run main.py and check /output/entry.txt.

Checks the gate's rules: UTF-8 text, 1-200 characters, single line,
not only whitespace.
"""

import subprocess
import sys

ENTRY = "/output/entry.txt"


def main() -> int:
    result = subprocess.run([sys.executable, "main.py"], check=False)
    if result.returncode != 0:
        print(f"FAIL: main.py exited with code {result.returncode}")
        return 1

    with open(ENTRY, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")  # raises on invalid UTF-8
    line = text.rstrip("\n")
    assert "\n" not in line, "FAIL: entry is not a single line"
    assert 1 <= len(line) <= 200, f"FAIL: length {len(line)} out of range 1-200"
    assert line.strip(), "FAIL: entry is only whitespace"

    print(f"PASS: {len(line)} chars, single line, valid UTF-8")
    print(f"Entry: {line!r}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
