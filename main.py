#!/usr/bin/env python3
"""make.fun entry: the worst excuse for replying "k" to a three-paragraph message."""
import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
LINE = "I dropped my phone in the sink, fished it out with one wet thumb, and 'k' was the only survivor of your three paragraphs."


def write_entry():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    write_entry()
