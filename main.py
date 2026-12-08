#!/usr/bin/env python3
"""Writes the bold-line entry to /output/entry.txt.

Entry for make.fun bounty "One Bold Line: Crypto and AI Predictions
for 2027": a single bold, specific, checkable prediction about how
crypto and AI compound over 2027.
"""

import os
import sys

LINE = "In 2027, AI agents will pay each other over $1 billion a month in stablecoins for compute, data and labour."


def validate_line(line):
    """Check the entry line against the gate: 1-200 chars, one line."""
    if not line or not line.strip():
        raise ValueError("entry line must not be empty")
    if line != line.strip():
        raise ValueError("entry line must not start or end with whitespace")
    if len(line) > 200:
        raise ValueError("entry line must be at most 200 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    return line


def main():
    line = validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    # Re-read verification: confirm what landed on disk is exactly the line.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise ValueError("re-read check failed: entry.txt does not match the entry line")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
