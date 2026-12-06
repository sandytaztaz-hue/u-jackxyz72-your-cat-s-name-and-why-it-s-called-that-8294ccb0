"""Write one cat-name answer to a file.

This little script holds a single sentence naming a cat and explains the
name in that same sentence. Running it drops the sentence into a text file
so the entry can be picked up and judged as one line.
"""

import os
import sys

ENTRY = "Turnstile — he blocks the doorway and charges one chin scratch per crossing, and guests who won't pay wait in the hall."


def fail(message):
    """Print a plain error and stop with a failing exit code."""
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def main():
    """Check the sentence, then write it out with no trailing newline."""
    if "\n" in ENTRY or "\r" in ENTRY:
        fail("the entry must be a single line")

    line = ENTRY.strip()
    if not line:
        fail("the entry is empty")
    if len(line) > 280:
        fail("the entry is longer than 280 characters")

    target = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    folder = os.path.dirname(target)
    try:
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(line)
    except OSError as exc:
        fail(f"could not write {target}: {exc}")

    print(f"wrote {len(line)} characters to {target}")


if __name__ == "__main__":
    main()
