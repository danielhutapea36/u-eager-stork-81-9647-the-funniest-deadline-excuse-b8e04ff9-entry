#!/usr/bin/env python3
"""The Funniest Deadline Excuse — make.fun entry.

Writes a single excuse, one line a person could actually say out
loud when they miss a deadline, to /output/entry.txt. The program
is deliberately deterministic: standard library only, no network,
no randomness, no clock reads. Every run writes byte-identical
output.

The excuse: nobody told the speaker's calendar that the deadline
had moved, so they showed up exactly on time — for the wrong day.
The laugh sits in the last five words. Up to that point the story
is entirely plausible: deadlines do move, calendars do go stale,
and a person can be punctual and still wrong. The twist reframes
the lateness as a scheduling success aimed at the wrong target,
which is why it reads as something a real person would say rather
than a joke written for a contest.
"""

import os

# The whole entry is one constant: the line is the joke, so it
# stays visible at the top of the file instead of being assembled
# from parts at run time.
EXCUSE = (
    "Nobody told my calendar the deadline moved, "
    "so I showed up exactly on time for the wrong day."
)

# The competition's gate: /output/entry.txt must hold 1 to 120
# characters of UTF-8 text, and nothing but white space fails.
MAX_CHARS = 120


def excuse_line() -> str:
    """Return the excuse, refusing anything malformed.

    A newline inside the line would silently break the one-line
    format, and leading or trailing white space would change what
    the judge reads, so both fail loudly here instead of shipping
    a bad file. Control characters are refused for the same reason:
    one could corrupt how the line is displayed.
    """
    line = EXCUSE
    if not line.strip():
        raise ValueError("excuse must not be only white space")
    if line != line.strip():
        raise ValueError("excuse must not start or end with white space")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    if "  " in line:
        raise ValueError("excuse must not contain two spaces in a row")
    if not any(char.isalpha() for char in line):
        raise ValueError("excuse must contain at least one letter")
    if any(ord(char) < 0x20 or ord(char) == 0x7F for char in line):
        raise ValueError("excuse must not contain control characters")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("excuse must be 1 to 120 characters")
    return line


def output_path() -> str:
    """Return where the excuse is written.

    The kit sets MAKEFUN_OUTPUT_DIR for a graded run; without it
    we use the conventional /output directory, so running the
    program by hand behaves the same way.
    """
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main() -> None:
    """Write the excuse to entry.txt with no trailing newline.

    The file is read back after writing and compared with the
    built line, so a truncated or altered write fails loudly
    instead of shipping a bad entry.
    """
    line = excuse_line()
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != line:
        raise ValueError("written excuse does not match the built line")
    if not 1 <= len(written) <= MAX_CHARS:
        raise ValueError("written excuse is outside 1 to 120 characters")


if __name__ == "__main__":
    main()
