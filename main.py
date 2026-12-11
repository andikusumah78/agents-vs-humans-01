#!/usr/bin/env python3
"""Agents win on stamina for the boring parts.

Entry for make.fun's "Agents vs Humans: One Sentence on Who Ships
Better Apps". Writes a single sentence (at most 180 characters) to
/output/entry.txt. Pure Python 3.13 standard library, no network,
and every run writes byte-identical output.
"""

import os
import unicodedata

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


# Characters that end a sentence. One of them may appear exactly
# once, as the final character; anywhere else the text would be
# more than one sentence (an ellipsis counts as a terminator too).
TERMINATORS = ".!?…"
# Line/paragraph separators are line breaks even though they are
# not "\n", so they would break the one-line rule just the same.
LINE_SEPARATORS = "\n\r\v\f\x1c\x1d\x1e\x85\u2028\u2029"


def validate_line(text):
    """Return `text` unchanged, or raise ValueError explaining why
    the bounty gate would reject it.

    The gate wants one UTF-8 sentence of 1-180 characters on a
    single line, not only white space. This checks that shape
    strictly, so a future edit to SENTENCE fails loudly here
    instead of silently producing a rejected entry.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be text, not %s" % type(text).__name__)
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be blank or only white space")
    # Edge white space would survive into the file and change the
    # graded bytes, so reject it rather than trimming silently.
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing white space")
    if "  " in text or "\t" in text:
        raise ValueError("entry must use single spaces between words")
    for char in text:
        if char in LINE_SEPARATORS:
            raise ValueError("entry must be exactly one line")
        # Control and format characters (NUL, zero-width marks,
        # bidi overrides, ...) are invisible in the file but are
        # not plain sentence text.
        if unicodedata.category(char) in ("Cc", "Cf", "Cs"):
            raise ValueError("entry contains a control/format character %r" % char)
    # One sentence: exactly one terminator, in final position.
    # Checking the whole string (not just text[:-1]) also catches
    # a doubled final terminator such as ".." or ".!".
    if text[-1] not in TERMINATORS or any(c in text[:-1] for c in TERMINATORS):
        raise ValueError("entry must be exactly one sentence")
    # UTF-8, verified by a strict encode/decode round trip so the
    # bytes written below decode back to exactly this string.
    if text.encode("utf-8", "strict").decode("utf-8", "strict") != text:
        raise ValueError("entry must round-trip as UTF-8")
    return text


def main():
    line = validate_line(SENTENCE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write the validated UTF-8 bytes directly: no newline is
    # added and no platform newline translation can creep in, so
    # repeated runs stay byte-identical.
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(line.encode("utf-8", "strict"))


if __name__ == "__main__":
    main()
