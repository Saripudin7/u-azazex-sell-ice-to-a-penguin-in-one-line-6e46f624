#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — make.fun entry.

Writes a single original one-line pitch (1-199 characters) to
<MAKEFUN_OUTPUT>/entry.txt. Standard library only, fully deterministic:
the same bytes are written on every run.
"""

import os
import sys

# The pitch. Original angle: the penguin does not need more ice — it needs
# ice with a backstory, sold in the penguin economy (one shiny pebble).
# Deliberately avoids the snow / cold / fish jokes the judge has heard
# a hundred times.
ENTRY = (
    "This cube spent 10,000 years aging in a glacier, was hand-cut, and "
    "arrives with a tiny umbrella \u2014 yours for one shiny pebble. "
    "Your iceberg is free, but it has no backstory."
)

MAX_CHARS = 199


def validate(text: str) -> None:
    """Guard: the entry must pass the competition gate (RULES.txt)."""
    if not isinstance(text, str):
        raise SystemExit("entry must be a string")
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(
            f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    # Must be encodable as UTF-8, exactly as the gate reads it.
    text.encode("utf-8")


def main() -> int:
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    # Write the line exactly, no trailing newline: the file is the entry.
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read back and verify: what the grader reads must be exactly ENTRY.
    with open(entry_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit("verification failed: entry.txt differs from ENTRY")
    print(f"wrote {len(ENTRY)} characters to {entry_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
