#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, checkable prediction for crypto and AI in 2027
to /output/entry.txt.
"""

import os

PREDICTION = (
    "In 2027, AI agents will pay each other over $1 billion a month "
    "in stablecoins for compute, data and labour."
)


def validate_entry(line: str) -> str:
    """The sealed scorer only accepts 1-200 non-blank UTF-8 characters."""
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("entry must not be blank")
    if not 1 <= len(cleaned) <= 200:
        raise ValueError(f"entry length {len(cleaned)} out of range")
    return cleaned


def main() -> None:
    line = validate_entry(PREDICTION)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
