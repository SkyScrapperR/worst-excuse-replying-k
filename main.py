#!/usr/bin/env python3
"""Entry for make.fun: "The Worst Excuse for Replying k to a
Three-Paragraph Message".

Writes one funny one-line excuse for replying "k" to a three-paragraph
message to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback: /output/entry.txt).
Stdlib only, no network, fully deterministic.

Why this line: a clean two-beat contrast instead of a clever mechanism.
The heart felt every word of the three paragraphs; the thumbs felt
nothing, so they sent 'k'. Specific (three paragraphs, one letter),
vivid (thumbs as a separate, indifferent agent), and the punchline is
the final clause — the thumbs' indifference, not an election, not stage
fright, not autocorrect. Short, one breath, and it reads like something
a person would actually say.
"""

import os
import sys

# Two beats: the person felt everything, the thumbs felt nothing.
# The joke is the thumbs' indifference, delivered in the final clause.
LINE = (
    "Your three paragraphs made me feel things. My thumbs felt nothing, "
    "so they sent 'k'."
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
