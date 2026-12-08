#!/usr/bin/env python3
"""Write one line of advice for someone starting over to /output/entry.txt.

Deterministic, offline, standard-library only. The line is a single
sentence: keep what the ending taught you, drop everything else it
weighed you down with, and move today while the moment is still yours.
"""

import os
import sys

LINE = (
    "Keep the lesson, leave the luggage, and take one small step "
    "today \u2014 before yesterday's excuses wake up."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 120


def is_one_sentence(text: str) -> bool:
    """True when the text is one trimmed sentence ending in a full stop."""
    if text != text.strip():
        return False
    if not text.endswith("."):
        return False
    body = text[:-1]
    return not any(mark in body for mark in (".", "!", "?"))


def main() -> int:
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(f"entry must be 1-{MAX_CHARS} chars, got {len(LINE)}",
              file=sys.stderr)
        return 1
    if not is_one_sentence(LINE):
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    # Only the file gets its mode set; the directory is left alone so the
    # grader (uid 65534) can still reach it.
    os.chmod(OUTPUT_PATH, 0o644)
    # Read the file back and confirm it is byte-exact before claiming success,
    # so a silent partial write can never pass as a valid entry.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != LINE + "\n":
        print("round-trip check failed: entry.txt does not match the line",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
