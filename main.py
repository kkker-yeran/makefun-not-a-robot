#!/usr/bin/env python3
"""Write the competition entry line to /output/entry.txt."""

import os

ENTRY = "I clicked every traffic light, then realized I was the only one in the crosswalk \u2014 a robot would have read the instructions."

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
