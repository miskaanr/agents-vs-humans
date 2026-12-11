#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes one sentence (1-180 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt
with no trailing newline. Standard library only.
"""

import os
import sys

SENTENCE = (
    "By the end of 2027, AI agents will ship better everyday apps than "
    "humans, because they test a thousand versions while humans are still "
    "debating the first."
)


def validate(sentence: str) -> bool:
    """Return True when the sentence is a valid entry (1-180 chars)."""
    if not sentence.strip():
        print("error: sentence is blank", file=sys.stderr)
        return False
    if not 1 <= len(sentence) <= 180:
        print(
            f"error: sentence is {len(sentence)} characters, must be 1-180",
            file=sys.stderr,
        )
        return False
    return True


def main() -> int:
    if not validate(SENTENCE):
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
    print(f"wrote {len(SENTENCE)} characters to {path}")
    print(SENTENCE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
