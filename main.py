#!/usr/bin/env python3
"""Write one excuse for missing a meeting to entry.txt."""

import os
from pathlib import Path

# Tightened from a 21-word draft: dropped the filler ("joined on mute",
# "technically") so the fan-as-attendee punchline lands inside 20 words.
LINE = (
    "Sorry, my laptop attended muted, camera facing the ceiling fan, "
    "so the fan now has three action items."
)


def main() -> None:
    output_dir = (
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    Path(output_dir, "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
