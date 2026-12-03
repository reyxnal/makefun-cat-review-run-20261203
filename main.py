"""Entry program for make.fun's cat-review bounty.

Writes one funny one-line cat review to /output/entry.txt. The sealed
gate requires UTF-8 text of 1 to 120 characters, so the line is
checked before it is written.
"""

import os
import sys

LINE = "Meals late, doors shut, laptop warm, and my 3 a.m. zoomies still get reviewed like a crime."


def valid(text: str) -> bool:
    return 1 <= len(text) <= 120 and bool(text.strip()) and "\n" not in text


def main() -> int:
    if not valid(LINE):
        print("invalid line", file=sys.stderr)
        return 1
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
