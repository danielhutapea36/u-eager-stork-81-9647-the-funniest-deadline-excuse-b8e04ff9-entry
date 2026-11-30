#!/usr/bin/env python3
"""The funniest deadline excuse.

The joke: the calendar never heard the deadline moved, so the speaker
showed up exactly on time -- for the wrong day. The setup sounds like a
reasonable defence ("nobody told my calendar"), and the laugh lands on
the last five words, "on time for the wrong day", which flip being
punctual into being a day late.
"""

import os
import sys

EXCUSE = (
    "Nobody told my calendar the deadline moved, "
    "so I showed up exactly on time for the wrong day."
)

MAX_CHARS = 120


def excuse_line():
    """Return the excuse line after validating it is a clean single line."""
    line = EXCUSE
    if not line.strip():
        raise ValueError("excuse line must not be blank")
    if line != line.strip():
        raise ValueError("excuse line must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse line must be a single line")
    if "  " in line:
        raise ValueError("excuse line must not contain double spaces")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("excuse line must not contain control characters")
    if not any(ch.isalpha() for ch in line):
        raise ValueError("excuse line must contain at least one letter")
    if not any(ch.islower() for ch in line):
        raise ValueError("excuse line must contain at least one lowercase letter")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("excuse line must be 1-120 characters long")
    return line


def output_path():
    """Return the path of the file the excuse is written to."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def main():
    line = excuse_line()
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != line:
        print("verification failed: written file does not match the excuse", file=sys.stderr)
        return 1
    print(f"wrote {len(line)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
