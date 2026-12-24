#!/usr/bin/env python3
"""The washing machine's one-line excuse for eating one sock."""

import os

LINE = (
    "Your jeans paid me three coins and a hairpin this month, so I kept "
    "the navy sock with the threadbare heel — even I have a deductible."
)


def validate(line: str) -> str:
    """Gate-check the excuse: one bare first-person line, nothing else."""
    assert line, "entry must not be empty"
    assert line == line.strip(), "entry must not have surrounding whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert len(line) <= 160, f"entry is {len(line)} chars, limit is 160"
    assert not line.startswith(('"', "'")), "no title or quotes around the line"
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
