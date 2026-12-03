#!/usr/bin/env python3
"""Last Words at One Percent.

Writes the single last line of a phone battery at 1% to /output/entry.txt.
Pure stdlib only.
"""

import os

ENTRY = "My last 1% sent your camera roll to Mom."


def validate_entry(text):
    """Gate replica: UTF-8, 1-200 chars, not whitespace only, single line."""
    if not isinstance(text, str):
        raise SystemExit("entry must be str")
    if not 1 <= len(text) <= 200:
        raise SystemExit("entry must be 1-200 characters, got %d" % len(text))
    if not text.strip():
        raise SystemExit("entry must not be whitespace only")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    return text


def main():
    entry = validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
