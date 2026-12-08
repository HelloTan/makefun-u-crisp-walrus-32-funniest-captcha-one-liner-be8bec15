#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry.

A program that writes one line, spoken by a CAPTCHA challenge to a human
proving they are not a robot, to /output/entry.txt.

The joke: the machine catches the human missing a traffic light — and treats
the mistake as the proof. Robots never miss. Being imperfect is the most
human thing you can do, and the CAPTCHA knows it. Polite, suspicious, and
faintly smug, exactly as a CAPTCHA should be.

Deterministic: the same single line on every run.
"""

import os

LINE = (
    "Please select all images with a traffic light. "
    "You missed one. "
    "Don't worry \u2014 so do most humans. "
    "Robots never do."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
