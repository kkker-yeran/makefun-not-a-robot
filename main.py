#!/usr/bin/env python3
"""Write the competition entry line to /output/entry.txt.

The entry line is written verbatim, then read back and verified so a
silent write failure can never produce a wrong or empty submission.
"""

import os
import sys

ENTRY = "I clicked every traffic light, then realized I was the only one in the crosswalk \u2014 a robot would have read the instructions."

OUTPUT_PATH = "/output/entry.txt"

# A one-line entry should never be empty and should stay well within
# a single short paragraph.
MIN_ENTRY_LENGTH = 1
MAX_ENTRY_LENGTH = 500


def validate_entry(text):
    """Check the entry is non-empty and within the expected length."""
    if not text:
        raise ValueError("entry text must not be empty")
    if not MIN_ENTRY_LENGTH <= len(text) <= MAX_ENTRY_LENGTH:
        raise ValueError(
            "entry length %d outside expected range %d-%d"
            % (len(text), MIN_ENTRY_LENGTH, MAX_ENTRY_LENGTH)
        )


def write_entry(path, text):
    """Write the entry and read it back to prove it landed verbatim."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise RuntimeError(
            "verification failed: %s does not match the entry text" % path
        )
    return written


def main():
    validate_entry(ENTRY)
    write_entry(OUTPUT_PATH, ENTRY)
    print("Wrote %d characters to %s" % (len(ENTRY), OUTPUT_PATH))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, RuntimeError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        sys.exit(1)
