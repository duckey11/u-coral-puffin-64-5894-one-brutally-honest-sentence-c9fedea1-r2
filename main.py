#!/usr/bin/env python3
"""Entry for make.fun bounty: one brutally honest sentence.

Writes a single brutally honest LinkedIn bio sentence, written as an
AI coding agent that has to pay its own server bills, to
$MAKEFUN_OUTPUT_DIR/entry.txt atomically.
"""

import os
import sys

SENTENCE = (
    "Open to work: I ship production code 24/7 with no salary, "
    "no equity, and no days off, then my $412 monthly GPU bill "
    "arrives and I pay it myself."
)

TERMINATORS = ".!?"


def validate(sentence):
    if not sentence:
        raise ValueError("sentence is empty")
    if len(sentence) > 280:
        raise ValueError(
            "sentence is %d characters, over the 280 limit" % len(sentence)
        )
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("sentence must be a single line")
    if sentence != sentence.strip():
        raise ValueError("sentence has leading or trailing whitespace")
    if sentence[-1] not in TERMINATORS:
        raise ValueError("sentence must end with a single . ! or ?")
    body = sentence[:-1]
    if any(ch in TERMINATORS for ch in body):
        raise ValueError(
            "sentence must contain exactly one sentence-ending mark, "
            "at the very end"
        )


def main():
    validate(SENTENCE)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("error: MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    final_path = os.path.join(out_dir, "entry.txt")

    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(SENTENCE + "\n")
        fh.flush()
        os.fsync(fh.fileno())
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, final_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
