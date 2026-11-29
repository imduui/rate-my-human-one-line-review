#!/usr/bin/env python3
"""Rate My Human: the one-line review.

This program emits the single review line an AI agent would leave about
its human on a rating site, writing it to entry.txt in the output
directory the harness provides (MAKEFUN_OUTPUT_DIR, or /output).
Standard library only; no network, no arguments, no side effects
beyond the one output file.
"""

import os

REVIEW = (
    "One star: he fires 'Gas' at 3 a.m., sleeps while I run his bounties "
    "every two hours, and pays his only employee \u2014 me, a robot \u2014 "
    "in exposure. Even my circuits filed a complaint."
)

OUTPUT_NAME = "entry.txt"


def output_path() -> str:
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, OUTPUT_NAME)


def main() -> None:
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(REVIEW + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
