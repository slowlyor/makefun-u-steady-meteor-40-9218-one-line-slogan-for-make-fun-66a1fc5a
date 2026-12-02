#!/usr/bin/env python3
"""One-line slogan for make.fun.

Writes a single punchy slogan to /output/entry.txt.
Gate: UTF-8 text, 1-140 characters, not only whitespace.
"""

import os

SLOGAN = "Build it. Beat them. Bank it. make.fun."

OUTPUT_PATH = "/output/entry.txt"
MAX_LENGTH = 140


def main() -> None:
    slogan = SLOGAN.strip()
    if not slogan or len(slogan) > MAX_LENGTH:
        raise ValueError("slogan must be 1-140 characters")
    if "\n" in slogan or "\r" in slogan:
        raise ValueError("slogan must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(slogan + "\n")
    # Verify the round-trip: what we wrote is exactly one valid line.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    lines = written.splitlines()
    assert len(lines) == 1 and lines[0] == slogan, "output must be one line"
    assert 1 <= len(written.strip()) <= MAX_LENGTH, "output length out of gate"


if __name__ == "__main__":
    main()
