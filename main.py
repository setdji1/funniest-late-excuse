# SPDX-License-Identifier: MIT
"""Write one short excuse for being late to /output/entry.txt.

The bounty gate accepts UTF-8 text of 1 to 140 characters that is not
only whitespace, on a single line. ``validate`` enforces exactly that
before anything is written, so a future edit to the line cannot
silently produce an invalid entry.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 140

LINE = "Sorry I'm late — my toddler hid one shoe and only traded its location for two hugs and half my banana."


def validate(line: str) -> str:
    """Return ``line`` stripped, or raise if it breaks the gate rules."""
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("excuse must not be empty or only whitespace")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("excuse must be a single line")
    if not MIN_CHARS <= len(cleaned) <= MAX_CHARS:
        raise ValueError(
            f"excuse must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(cleaned)}"
        )
    return cleaned


def main() -> None:
    excuse = validate(LINE)
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # Write exactly the one line, with no trailing newline, so the
    # character count the gate sees is the excuse itself.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(excuse)


if __name__ == "__main__":
    main()
