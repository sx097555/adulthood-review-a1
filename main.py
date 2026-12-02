#!/usr/bin/env python3
"""Adulthood, reviewed in one sentence.

Writes a single-line product review of being an adult to /output/entry.txt.
"""
import os

SENTENCE = (
    "Adulthood: you can eat ice cream for dinner, but freedom turns out "
    "to cost rent, a bad back, and answering emails forever."
)
# Gate: entry.txt must be one line, 1-160 chars, <= 25 words, no links.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
