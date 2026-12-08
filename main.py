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


def main() -> None:
    # The sealed scorer only accepts 1-200 non-blank UTF-8 characters.
    line = PREDICTION.strip()
    assert 1 <= len(line) <= 200, f"entry length {len(line)} out of range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
