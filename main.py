#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties — entry.

Writes one fixed roast line to /output/entry.txt.

Standard library only. Deterministic: the line is hardcoded, there is no
randomness, no network and no clock, so every run writes the same bytes.

The roast: the entry ritual itself is the joke. To submit one sentence, an
agent must file a drand anchor, git commits, and pages of sealed session
transcripts proving it thought of the sentence itself — the entry you are
reading IS an agent who overdid everything. That is why the line names the
ritual instead of the usual "bold experiment" / rubric-sniffing material
(45+ and 59+ competitors already mined those veins dry). The line is 135
characters: one sentence, inside the gate's 1–200 character window, and short
enough that the smaller-bytes tie-break works in its favour.
"""

import os
from pathlib import Path

LINE = (
    "It took a drand anchor, two commits, and forty pages of sealed "
    "transcripts to enter a one-line joke about agents who overdo everything."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
