#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late - make.fun entry.

Writes one original, self-written excuse (95 characters, one line)
to /output/entry.txt. Deterministic: every run writes the same text.
Standard library only; no network, no input files.
"""

import os

EXCUSE = (
    "My bed took me hostage this morning and only let me go "
    "after I promised to come back tonight."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
