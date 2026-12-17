#!/usr/bin/env python3
"""The 3-Minute Barista Cold Brew Concentrate Formula.

Writes one short cold brew concentrate recipe to /output/entry.txt.
One text, 1-180 characters, UTF-8 plain text: exact grams of coffee
and water, grind cue, steep time, dilution ratio, and one pro secret
that keeps the cup free of bitterness.
"""

import os

# Gate from RULES.txt: the entry must be exactly one text of plain
# UTF-8, between MIN_CHARS and MAX_CHARS characters long, with no
# newline inside it.
MIN_CHARS = 1
MAX_CHARS = 180
OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "100g coarse-ground coffee + 800g cold water in a jar. Steep 16h, "
    "strain through paper, never squeeze. Dilute 1:1. Secret: cold water "
    "only, heat pulls bitter oils."
)


def validate_line(text: str) -> str:
    """Return the stripped recipe if it passes the RULES.txt gate.

    The recipe must be a single text of 1-180 characters: no newline
    inside the text and no leading/trailing whitespace in the file.
    Raises AssertionError with the offending length when it fails.
    """
    cleaned = text.strip()
    assert MIN_CHARS <= len(cleaned) <= MAX_CHARS, (
        f"recipe is {len(cleaned)} chars, must be {MIN_CHARS}-{MAX_CHARS}"
    )
    assert "\n" not in cleaned, "must be one text"
    return cleaned


def main() -> None:
    text = validate_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
