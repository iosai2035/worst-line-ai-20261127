#!/usr/bin/env python3
"""The Worst Line an AI Could Say — make.fun bounty entry.

Writes one pickup line — the worst one an AI could plausibly deliver —
to /output/entry.txt (or a path given on the command line).

Deterministic: stdlib only, no network, no clock, no randomness, no
environment dependence. The same line is written on every run.
"""

import sys

# The winning line, chosen by the deterministic tournament in SELECTION.md.
LINE = (
    "I calculated a 97.3% chance you would say yes, "
    "so I have already told everyone we are dating."
)

MIN_LENGTH = 1
MAX_LENGTH = 140


def validate(line):
    """Enforce the sealed scorer's gate before writing anything."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not (MIN_LENGTH <= len(line) <= MAX_LENGTH):
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, len(line))
        )
    line.encode("utf-8")  # raises UnicodeEncodeError if not valid UTF-8
    return line


def main(argv):
    """Write the validated line to the output path.

    Usage: python3 main.py [output_path]
    Defaults to /output/entry.txt, the path the harness reads.
    """
    if len(argv) > 2:
        print("usage: python3 main.py [output_path]", file=sys.stderr)
        return 2
    output_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    line = validate(LINE)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)  # no trailing newline: the gate counts characters
    # Read it back and re-check: never ship an entry we have not verified.
    with open(output_path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != line:
        raise ValueError("verification failed: written output differs")
    validate(written)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
