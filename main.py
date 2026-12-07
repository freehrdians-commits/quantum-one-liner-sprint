"""Quantum One-Liner Sprint entry.

A program that writes exactly one funny line, spoken by a quantum
computer, to /output/entry.txt. The line is a single sentence: the
machine has already answered in every possible way at once, and is
only waiting for someone to look at it so it can be wrong in exactly
one of them.
"""

import os

LINE = (
    "I answered your question before you asked it, in every possible "
    "way at once -- now I'm just waiting for you to look at me so I "
    "can be wrong in exactly one of them."
)

MAX_CHARS = 280
OUTPUT_PATH = os.path.join(
    os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
)


def main():
    text = LINE.strip()
    assert 1 <= len(text) <= MAX_CHARS, "line must be 1-280 characters"
    assert text.strip(), "line must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
