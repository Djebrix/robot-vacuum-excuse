#!/usr/bin/env python3
"""Robot vacuum excuse: writes one line to /output/entry.txt.

Standard library only. Deterministic: the same line every run.
"""

import os
import sys

MAX_CHARS = 120

LINE = "The dust under the sofa filed a restraining order against me. I have to stay away. It's the law."


def main() -> int:
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(f"line is {len(LINE)} chars, must be 1..{MAX_CHARS}", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("line must be a single line", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("line must not be only whitespace", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("line must not start or end with whitespace", file=sys.stderr)
        return 1
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
