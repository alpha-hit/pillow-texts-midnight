#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight — one-line entry.

Brief: one short funny line, the message a pillow would send the person
sleeping on it at midnight, within 140 characters, finishing with a
period. Judged head-to-head on the pillow's voice, punchline timing and
freshness, funny counting most.

Three original candidates drafted in this session:

1. "12:00 a.m. — You've owed me 214 hours of sleep since March; I'm
   collecting tonight, so stop scrolling and lie still."
   Rejected: sleep-debt ledger is specific, but the ending is an
   instruction, not a twist; the laugh lands mid-line and fades.

2. "12:00 a.m. — You've flipped me 9 times tonight hunting the cold
   side; it just texted back: it's seeing the couch now."
   CHOSEN: timestamped text-message voice, a concrete count (9 flips),
   the universally hunted cold side as the fresh angle, and the twist
   saved for the last five words — the cold side is cheating with the
   couch, which also echoes the texting premise.

3. "12:00 a.m. — Day 312 of holding your head up while you drool
   through my case; tomorrow I'm unionizing with the mattress."
   Rejected: vivid and specific, but drool gross-out plus union joke
   is a familiar pillow-complaint shape; weaker surprise than (2).
"""

import os

LINE = (
    "12:00 a.m. — You've flipped me 9 times tonight hunting the cold "
    "side; it just texted back: it's seeing the couch now."
)


def validate(line: str) -> None:
    """Enforce the brief: one line, at most 140 characters, ends '.'."""
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= 140, f"entry is {len(line)} characters, over 140"
    assert line.endswith("."), "entry must finish with a period"


def emit(line: str) -> None:
    """Print the line and, when the grader provides an output
    directory, leave it there as output.txt as well."""
    print(line)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "output.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")


def main() -> None:
    validate(LINE)
    emit(LINE)


if __name__ == "__main__":
    main()
