#!/usr/bin/env python3
"""Write a one-line refrigerator complaint at 2 AM."""

import os

ENTRY = (
    "Close the door. It's 2 AM, the milk died in October, the rice is "
    "suing for neglect, and emotional support cheese is not a food group."
)
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 139


def validate(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 139 characters")
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if any(char in text for char in "\n\r\t"):
        raise ValueError("entry must be one line")
    return text


def main():
    entry = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
