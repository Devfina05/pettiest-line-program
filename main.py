#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes a single line (at most 140 characters) to /output/entry.txt:
the pettiest thing a piece of software has ever done to a person.

Deterministic: the line is a fixed string, stdlib only, no network,
no randomness, no clock. Running the program twice produces
byte-identical output.
"""

import os

LINE = (
    "My printer waited until the deadline to run out of ink, "
    "then printed its low-ink warning in flawless, smug color."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE.strip()
    assert text, "entry line must not be empty"
    assert len(text) <= 140, f"entry line is {len(text)} chars, over the 140 cap"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(text)
    print(f"chars: {len(text)}")


if __name__ == "__main__":
    main()
