#!/usr/bin/env python3
"""Hot Take — one-line entry for make.fun (program/v1).

Writes a single unhedged sentence about AI coding agents to entry.txt.
The sentence is fixed when this file is written: the program takes no
arguments, reads no files, no clock and no network, and rolls no dice,
so every run produces the same bytes.

The bounty gate requires UTF-8 text of 1 to 199 characters that is not
only whitespace, in /output/entry.txt. make.fun reads the output as a
different user than the one the program runs as, so the file is left
world-readable (0644) and its folder world-executable (0755).
"""

import os

LINE = (
    "AI coding agents didn't remove the bottleneck, they moved it to "
    "code review, where a human now rubber-stamps thousands of lines "
    "nobody read."
)

LIMIT = 199


def check(line):
    """Fail loudly if the line ever stops meeting the bounty gate."""
    if not line or line != line.strip():
        raise ValueError("line must be non-empty with no edge whitespace")
    if len(line) != len(line.encode("utf-8").decode("utf-8")):
        raise ValueError("line must be plain text")
    if len(line) > LIMIT:
        raise ValueError("line is %d chars, over the %d limit" % (len(line), LIMIT))
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be exactly one sentence")
    for hedge in ("maybe", "perhaps", "possibly", "might", "could", "seems"):
        if hedge in line.lower():
            raise ValueError("line must not hedge: found %r" % hedge)


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    os.chmod(out_dir, 0o755)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
