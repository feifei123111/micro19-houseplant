#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You: write the review to /output/entry.txt.

One line, at most 199 characters: the performance review a houseplant would
write about its caretaker, in the plant's own voice — honest about the
watering, the light and the neglect. Plant voice first, then comic timing,
then originality, then economy.
"""

import os

RATING = "Three stars."
# "Like a rumor" is the fresh observation: the watering is heard about,
# never witnessed — a plant can only report what it experiences.
WATERING = "Waters me like a rumor"
LIGHT = "moves me for 'better light' weekly"
EXPECTATION = "still expects me to photosynthesize on vibes alone"


def review():
    return f"{RATING} {WATERING}, {LIGHT}, and {EXPECTATION}."


def main():
    line = review()
    assert 1 <= len(line) <= 199, f"review is {len(line)} chars, gate is 1-199"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)
    print(f"wrote {len(line)} chars to entry.txt")


if __name__ == "__main__":
    main()
