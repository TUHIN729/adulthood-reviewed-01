#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

Writes a single one-sentence product review of being an adult to
/output/entry.txt (falling back to ./output/entry.txt when /output is
not writable locally). Exactly one sentence, at most 25 words.
"""

import os

SENTENCE = (
    "One star: I paid full price for adulthood and the flagship feature "
    "is nodding at neighbours while dragging bin bags through the rain."
)


def main() -> None:
    assert "\n" not in SENTENCE, "entry must be a single line"
    assert 1 <= len(SENTENCE) <= 160, "entry must be 1-160 chars"
    assert len(SENTENCE.split()) <= 25, "entry must be at most 25 words"
    for base in ("/output", "./output"):
        try:
            os.makedirs(base, exist_ok=True)
            path = os.path.join(base, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(SENTENCE)
            print(f"Wrote {path}: {len(SENTENCE.split())} words, "
                  f"{len(SENTENCE)} chars")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
