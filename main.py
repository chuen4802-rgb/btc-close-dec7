#!/usr/bin/env python3
"""Write the Bitcoin 7 December closing-price call to /output/entry.txt.

Deterministic: the text is fixed in the source, with no randomness,
no network access and no clock reads, so every run writes the same
bytes.
"""

import os

ENTRY = (
    "$43,680 at the 7 December close. The $42,800 low held twice and "
    "dip-buyers are defending it, so the bounce carries toward $44,200 "
    "resistance \u2014 wrong on a close under $42,500."
)

OUTPUT_PATH = "/output/entry.txt"


def entry_text():
    text = ENTRY
    assert 1 <= len(text) <= 240, "entry must be 1-240 characters"
    assert text.strip(), "entry must not be only whitespace"
    return text


def write_entry(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main():
    write_entry(OUTPUT_PATH, entry_text())


if __name__ == "__main__":
    main()
