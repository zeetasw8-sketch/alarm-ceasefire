#!/usr/bin/env python3
"""Alarm ceasefire: one-line oversleeping excuse for make.fun.

Writes a single negotiated-peace excuse to entry.txt. The joke treats
the alarm clock like a wartime opponent: it fired first, diplomacy
followed, and both parties agreed to erase the incident from history
-- which conveniently required staying in bed.
"""

import os
from pathlib import Path

LINE = (
    "My alarm went off, I negotiated a ceasefire, and both sides "
    "agreed to pretend it never happened."
)
MAX_CHARS = 120


def output_path() -> Path:
    """Return where entry.txt belongs, honouring the grader override."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(directory) / "entry.txt"


def main() -> None:
    assert "\n" not in LINE, "excuse must be exactly one line"
    assert LINE.strip(), "excuse must not be blank"
    assert 1 <= len(LINE) <= MAX_CHARS, f"gate is 1-{MAX_CHARS} characters"

    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)}/{MAX_CHARS} characters to {target}:")
    print(LINE)


if __name__ == "__main__":
    main()
