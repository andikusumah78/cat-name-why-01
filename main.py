#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That - make.fun entry.

Writes one line of plain text - a cat's name and the real reason
behind it - to /output/entry.txt.

Pure standard library, deterministic: the same bytes on every run.
"""

import os

ENTRY_TEXT = (
    "Kopi \u2014 named for his kopi-tubruk coat, dark with a cream swirl, "
    "and for the 3 a.m. yowling that keeps me up like the coffee does."
)
DEFAULT_OUTPUT_DIR = "/output"
MAX_CHARS = 280
NAME_REASON_SEPARATOR = "\u2014"


def resolve_output_path():
    """Return the entry.txt path, honouring MAKEFUN_OUTPUT_DIR if set.

    The grader may point the output elsewhere; anything else is the
    default /output/entry.txt. The directory is created if missing.
    """
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    os.makedirs(output_dir, exist_ok=True)
    return os.path.join(output_dir, "entry.txt")


def validate_entry(text):
    """The gate accepts UTF-8 text of 1 to 280 characters, one line.

    The brief also requires one line giving the cat's name AND the
    reason behind it, so the line must carry the name-reason separator
    with a non-empty name before it and a reason after it.
    """
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-280 characters"
    assert text == text.strip(), "entry must not have leading/trailing whitespace"
    assert "\n" not in text, "entry must be a single line"
    name, sep, reason = text.partition(NAME_REASON_SEPARATOR)
    assert sep, "entry must separate the cat's name from its reason"
    assert name.strip(), "entry must name the cat before the separator"
    assert reason.strip(), "entry must give the reason after the separator"
    return text


def main():
    path = resolve_output_path()
    text = validate_entry(ENTRY_TEXT)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
