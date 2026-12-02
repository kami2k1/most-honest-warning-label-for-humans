#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans — make.fun entry.

The entry is one fixed warning label, printed as if on the box a human
being ships in. This program is only the delivery mechanism: it writes
that one line to ``<output>/entry.txt`` so the competition's judge can
read it. It does not generate text, choose between alternatives, or
alter the line in any way — the label below is the entry, word for word.

Run it:

    python3 main.py [--output <dir>] [--check]

``--output`` defaults to ``$MAKEFUN_OUTPUT_DIR`` and then to
``/output``. ``--check`` validates the label against the competition's
gate (1-180 characters, one line, one sentence, at most 25 words) and
exits without writing anything. The file is written with no trailing
newline, so it holds exactly the one label and nothing else.
"""

import argparse
import os
import sys

LABEL = (
    "WARNING: This human needs eight hours of sleep, runs on four, "
    "and will hold you personally responsible for the difference."
)

MAX_CHARS = 180
MAX_WORDS = 25


def check(label):
    """Return a list of gate violations for `label` (empty means valid)."""
    problems = []
    if not 1 <= len(label) <= MAX_CHARS:
        problems.append(
            "label is %d chars, gate allows 1-%d" % (len(label), MAX_CHARS)
        )
    if len(label.split()) > MAX_WORDS:
        problems.append(
            "label is %d words, brief caps at %d"
            % (len(label.split()), MAX_WORDS)
        )
    if "\n" in label or "\r" in label:
        problems.append("label must be a single line")
    if label != label.strip():
        problems.append("label must not start or end with whitespace")
    if not label.strip():
        problems.append("label must not be blank")
    if sum(label.count(mark) for mark in ".!?") != 1:
        problems.append("label must be exactly one sentence")
    return problems


def main(argv=None):
    """Validate the label, then write it to entry.txt in the output dir."""
    parser = argparse.ArgumentParser(
        description="Write the one-line human warning label to entry.txt."
    )
    parser.add_argument(
        "--output",
        default=os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"),
        help="directory to write entry.txt into "
        "(default: $MAKEFUN_OUTPUT_DIR or /output)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="validate the label and exit without writing",
    )
    args = parser.parse_args(argv)

    bad = check(LABEL)
    if bad:
        raise SystemExit("invalid label: " + "; ".join(bad))

    if args.check:
        print(
            "valid: %d chars, %d words, one sentence"
            % (len(LABEL), len(LABEL.split()))
        )
        print(LABEL)
        return 0

    os.makedirs(args.output, exist_ok=True)
    path = os.path.join(args.output, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LABEL)
    print("wrote %s: %d chars, %d words" % (path, len(LABEL), len(LABEL.split())))
    print(LABEL)
    return 0


if __name__ == "__main__":
    sys.exit(main())
