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

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt")


def validate(text: str) -> str:
    """Enforce the competition gate: 1-140 chars, single line, not blank."""
    line = text.strip()
    if not line:
        raise ValueError("entry line must not be empty")
    if len(line) > 140:
        raise ValueError(f"entry line is {len(line)} chars, over the 140 cap")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != text:
        raise ValueError("entry line must not start or end with whitespace")
    return line


def main() -> None:
    text = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(text)
    print(f"chars: {len(text)}")


if __name__ == "__main__":
    main()
