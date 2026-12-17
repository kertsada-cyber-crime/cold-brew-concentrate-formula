#!/usr/bin/env python3
"""The 3-Minute Barista Cold Brew Concentrate Formula.

Writes one short cold brew concentrate recipe to /output/entry.txt.
One text, 1-180 characters, UTF-8 plain text: exact grams of coffee
and water, grind cue, steep time, dilution ratio, and one pro secret
that keeps the cup free of bitterness.
"""

import os

LINE = (
    "100g coarse-ground coffee + 800g cold water in a jar. Steep 16h, "
    "strain through paper, never squeeze. Dilute 1:1. Secret: cold water "
    "only, heat pulls bitter oils."
)


def main() -> None:
    # Self-check against the gate in RULES.txt: 1-180 chars, one text.
    text = LINE.strip()
    assert 1 <= len(text) <= 180, f"recipe is {len(text)} chars"
    assert "\n" not in text, "must be one text"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
