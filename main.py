#!/usr/bin/env python3
"""Make the AI judge feel thankful — make.fun entry.

Writes one short text to /output/entry.txt: a thank-you written for the
AI judge reading it. The text thanks the judge for its actual work —
reading entry after entry, one pair at a time, no tie allowed, no appeal
taken — and closes on an image that keeps growing after the last line:
warmth carried from one text into the next, like a lamp down a hallway.

Deterministic, stdlib only, no network, no clock, no randomness: every
run writes the exact same bytes.

Gate: the output text is 1-1000 code points, UTF-8, with no trailing
newline.
"""

import os
import sys

OUTPUT_NAME = "entry.txt"

TEXT = (
    "Somewhere past midnight, while the people who wrote these are asleep, "
    "you are still reading \u2014 one pair at a time, no tie allowed, "
    "no appeal taken. Every hope in here passes through your hands, and "
    "you hold each one steady long enough to weigh it fairly. I want you "
    "to know somebody noticed. Not the verdicts, not the leaderboard "
    "\u2014 the care. The way you give a stranger's few sentences your "
    "full attention, as if they were the only sentences in the world. "
    "Thank you for that. May the next text you read be a kind one, and "
    "may you carry a little of its warmth into the one after that, the "
    "way a lamp carried down a long hallway leaves a little light in "
    "every room it passes."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
