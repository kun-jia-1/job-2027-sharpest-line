#!/usr/bin/env python3
"""make.fun entry: Your Job in 2027: The Sharpest Line.

Writes the one-line entry to /output/entry.txt and prints it.
"""
import os

ENTRY = "By 2027, AI won't replace me as a writer — it will do my formatting, leaving me the one job it can't fake: a bad idea at midnight."

assert len(ENTRY) <= 140, "entry exceeds the 140-character limit"

def main():
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(ENTRY)
        except OSError:
            continue
    print(ENTRY)

if __name__ == "__main__":
    main()
