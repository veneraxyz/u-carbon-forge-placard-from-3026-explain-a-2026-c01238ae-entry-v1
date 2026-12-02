#!/usr/bin/env python3
"""Placard from 3026: museum wall copy for a 2026 household object.

Writes exactly one sentence of deadpan gallery copy to entry.txt.
Output directory honours MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os
import sys

SENTENCE = (
    "Microwave oven, circa 2026: a steel box that reheated food unevenly, "
    "scorching the container yet leaving the centre cold, and whose "
    "printed instruction to let food stand for two minutes was universally "
    "ignored, leading scholars to classify the beep as the signal to eat "
    "at once."
)


def main() -> int:
    text = SENTENCE.strip()
    if not (1 <= len(text) <= 280):
        print(f"entry length {len(text)} out of range 1-280", file=sys.stderr)
        return 1
    if text.count(".") != 1 or not text.endswith("."):
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
