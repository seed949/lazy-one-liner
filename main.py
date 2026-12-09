#!/usr/bin/env python3
"""Write one line: the funniest lazy one-liner.

The speaker put "be productive" on the to-do list three weeks ago. It
is still there — and honestly, so is the speaker. One sharp joke about
laziness that is self-aware, with no filler.
"""
import os

ENTRY = "I put 'be productive' on my to-do list three weeks ago — it's still there, and honestly, so am I."

# The entry is one line, exactly 97 characters, with no trailing newline.
# Self-aware laziness: the to-do item never moved, and neither did the
# person. Short, no filler.
# Gate (kit competition.yaml): /output/entry.txt must be UTF-8 text of
# 1 to 200 characters, not only white space.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
