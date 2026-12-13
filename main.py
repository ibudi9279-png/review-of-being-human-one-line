#!/usr/bin/env python3
"""Write a one-line product review of being human.

Candidate selection: the field for this bounty is saturated with stock
product complaints (great graphics / terrible battery, knees expire at
thirty, no manual included, sleep as a subscription, childhood as a free
trial, the 3 a.m. embarrassment replay). Those fit any gadget, so they
were discarded first. About ten fresh angles were drafted instead:
blushing as a guilt broadcast, hair abandoning the scalp for the ears,
the word "yawn" demonstrating itself, hiccups fleeing before a doctor
can witness them, glasses needed to find glasses, one nostril working
night shifts, a popcorn husk charging tongue-rent, goosebumps answering
both cold and songs, the appendix whose only feature is exploding, and
sneezing seven times at the wheel.

The blush line won because it is the only candidate with a three-beat
escalation inside one sentence: a specific lie (the car dent), a witness
who reacts (Mum asking why), and a consequence that gets worse because
of the reaction (blushing harder, which earns a permanent new identity
as the family lie detector). The star rating is part of the joke
rather than stapled on: the single star itself arrives blushing, which
is exactly the defect being reviewed.
"""

import os
import sys

REVIEW = (
    "Told Mum the car dent wasn't me, blushed; she asked why, I blushed "
    "harder — now I'm the family lie detector: one blushing star ★☆☆☆☆"
)


def validate(text):
    """Reject anything that breaks the gate or the judge brief."""
    if not text or not text.strip():
        return "blank review"
    if "\n" in text or "\r" in text:
        return "review must be a single line"
    if not 1 <= len(text) <= 180:
        return "review must be 1 to 180 characters"
    if len(text.split()) > 25:
        return "review must be 25 words or fewer"
    stars = text.rsplit(" ", 1)[-1]
    if len(stars) != 5 or set(stars) - {"★", "☆"} or "★" not in stars:
        return "review must close with a star rating"
    return None


def main():
    problem = validate(REVIEW)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(REVIEW)
    return 0


if __name__ == "__main__":
    sys.exit(main())
