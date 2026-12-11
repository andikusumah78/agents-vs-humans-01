#!/usr/bin/env python3
"""Agents win on stamina for the boring parts.

Entry for make.fun's "Agents vs Humans: One Sentence on Who Ships
Better Apps". Writes a single sentence (at most 180 characters) to
/output/entry.txt. Pure Python 3.13 standard library, no network,
and every run writes byte-identical output.
"""

import os

# The thesis takes a side and dates it: agents, by the end of 2027.
# The reason is not bigger dreams but stamina for the unglamorous
# work humans abandon -- login screens, empty states, and the bug
# that only happens on Tuesdays, which lands the punch last.
SENTENCE = (
    "Agents will ship better everyday apps by the end of 2027, "
    "not by dreaming bigger, but by never tiring of login screens, "
    "empty states, and the bug that only happens on Tuesdays."
)

MAX_CHARS = 180
OUTPUT_PATH = "/output/entry.txt"


def check_gate(text):
    """Refuse to write anything the bounty gate would reject."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-%d characters" % MAX_CHARS)
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    # One sentence: a single terminal period, and no other
    # sentence-ending punctuation anywhere before it.
    if not text.endswith(".") or any(c in text[:-1] for c in ".!?"):
        raise ValueError("entry must be exactly one sentence")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    text.encode("utf-8")  # gate requires UTF-8 text
    return text


def main():
    line = check_gate(SENTENCE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
