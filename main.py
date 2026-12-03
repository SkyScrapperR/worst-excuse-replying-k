#!/usr/bin/env python3
"""Entry for make.fun: "The Worst Excuse for Replying k to a
Three-Paragraph Message".

Writes one funny one-line excuse for replying "k" to a three-paragraph
message to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback: /output/entry.txt).
Stdlib only, no network, fully deterministic.

Why this line: it is specific (read it three times, drafted a reply twice
as long, then deleted it), vivid (a thumb with stage fright), and the
punchline lands on the last beat — the letter k itself is the only one
brave enough to show up. The joke is the gap between the effort poured
into the reply and the single letter that survived it.
"""

import os
import sys

LINE = (
    "I read it three times, teared up, wrote a reply twice as long, "
    "then deleted it \u2014 my thumb got stage fright and k was the only "
    "letter brave enough to show up."
)


def main() -> int:
    if not (1 <= len(LINE) <= 280):
        print(f"line length {len(LINE)} out of range 1-280", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("line has leading/trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in LINE:
        print("line must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the line, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and verify: the file must hold exactly the line, nothing more.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("entry.txt does not match the line after writing", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
