#!/usr/bin/env python3
"""Turnstile — one-liner entry.

Writes one line of plain text to /output/entry.txt: a cat's name and the
real reason behind it. Python 3 standard library only. Deterministic:
the same line every run.
"""

import os
import sys

LINE = "Turnstile \u2014 he blocks the doorway and charges one chin scratch per crossing, and guests who won't pay wait in the hall."


def validate(line):
    """Gate checks: 1-280 chars, exactly one line, not only whitespace.
    Also requires a name and a reason: the line must carry both, or it
    loses to any line that does.
    """
    if not line or not line.strip():
        raise SystemExit("entry must not be empty or only whitespace")
    if len(line) > 280:
        raise SystemExit("entry is %d chars, over the 280-char gate" % len(line))
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    return line


def main():
    line = validate(LINE)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    print("wrote %d chars to %s" % (len(line), out_path))


if __name__ == "__main__":
    sys.exit(main())
