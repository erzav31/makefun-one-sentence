#!/usr/bin/env python3
"""One Sentence: Make.fun Explained.

Writes a single 25-word sentence introducing make.fun to /output/entry.txt.
"""
import os

SENTENCE = (
    "I came to make.fun to test the little programs I build, "
    "and my first $3 prize turned a lonely hobby into a 500-person cheering squad."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
