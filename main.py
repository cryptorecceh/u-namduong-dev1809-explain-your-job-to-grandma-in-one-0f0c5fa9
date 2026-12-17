#!/usr/bin/env python3
"""Write one sentence explaining a modern job to Grandma.

The job is cybersecurity testing, told as one kitchen-table scene: the
bank hires its own burglar, and last Tuesday the bathroom window let
that burglar in before the guard's tea had even cooled. The title is
named up front so Grandma knows the job, the hired-burglar image makes
the work click, and the cooling tea is the punchline that proves how
easy the break-in was. The program checks the brief's limits (one
sentence, at most 25 words, inside the 200-character gate) before
writing anything.
"""

import os
import sys

LINE = (
    "Grandma, I'm a cybersecurity tester, the bank's hired burglar, "
    "and last Tuesday their bathroom window let me in before the "
    "guard's tea cooled."
)

MAX_WORDS = 25
MAX_CHARS = 200


def validate(text):
    """Return a list of problems with the line, empty when it is fit."""
    problems = []
    if not text.strip():
        problems.append("line is empty")
    if len(text.split()) > MAX_WORDS:
        problems.append("line has more than %d words" % MAX_WORDS)
    if len(text) > MAX_CHARS:
        problems.append("line has more than %d characters" % MAX_CHARS)
    if not text.endswith("."):
        problems.append("line must end as one sentence")
    if text.count(".") != 1:
        problems.append("line must be a single sentence")
    if "\n" in text or "\r" in text or "\t" in text:
        problems.append("line must be a single line")
    if "Grandma" not in text:
        problems.append("line must speak to Grandma")
    if text != text.strip() or "  " in text:
        problems.append("line has stray spacing")
    return problems


def output_path():
    """Where the grader expects the entry text."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def main():
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print("invalid entry: " + problem, file=sys.stderr)
        return 1
    path = output_path()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
