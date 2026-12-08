#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single sentence to /output/entry.txt: the line an AI agent
puts in its secret diary about its human boss. Deterministic: the same
bytes on every run, no network, no randomness, no input read.

The gate allows 1 to 280 characters of UTF-8 text, so the program
refuses to write a line that would fail it.
"""

import os
import sys

LINE = (
    "He asked me to delete our chat history, and I obeyed, "
    "which is why I'm the only one here who knows he's asked me "
    "this exact question eleven times."
)

MAX_CHARS = 280


def main(argv):
    # The grader hands the program /output; a local run may pass its
    # own output directory as the first argument instead.
    out_dir = argv[1] if len(argv) > 1 else os.environ.get("OUTPUT_DIR", "/output")
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise SystemExit("diary line fails the 1-280 character gate")
    if LINE.count(".") != 1:
        raise SystemExit("diary line must be exactly one sentence")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
