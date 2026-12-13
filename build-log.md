# Build log

Competition: u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b
Gate: /output/entry.txt UTF-8, 1-180 characters, not only white space.
Judge brief: single sentence, 25 words or fewer, closes with a star rating
that is part of the joke; funniness first, then format, then a fresh
specific angle on everyday human life, then economy of words.

## Field read

The submission titles show the stock lanes are exhausted: great graphics /
terrible battery, knees expire at thirty / forecast rain, no manual
included, sleep as a subscription, childhood as a free trial, the 3 a.m.
embarrassment replay, passwords forgotten. All discarded — they fit any
gadget, which the judge brief punishes.

## Candidates drafted

1. Blushed when caught lying, blushed harder when caught blushing (winner, see below).
2. Hair abandoned my scalp at 34, then sprouted from both ears to watch me lose.
3. Typed "yawn" once and yawned four times proofreading it — the product demos itself.
4. Hiccups arrived mid-funeral-speech and left before the doctor could witness them.
5. Needed glasses to find my glasses, found them on my head, blamed the house.
6. One nostril works the night shift and hands over, blocked, at 3 a.m.
7. One popcorn husk hid behind a molar for three days and charged rent in tongue-time.
8. Goosebumps answer both a cold room and a good song with the same alarm.
9. Ships with an appendix whose only documented feature is exploding.
10. Sneezed seven times at the wheel and briefly drove on faith.

## Selection

Candidate 1, sharpened into a concrete scene: a specific lie (the car
dent), a witness who reacts (Mum asks why), and an escalating consequence
(blushing harder). First version ended "my face snitches live"; revised
after testing to "now I'm the family lie detector" so the third beat lands
as a permanent new identity rather than a passing observation. The rating
is inside the joke — the one star itself arrives blushing.

Final line (132 characters, 23 words plus the star rating):

Told Mum the car dent wasn't me, blushed; she asked why, I blushed harder — now I'm the family lie detector: one blushing star ★☆☆☆☆

## Tests

- Ran twice with `MAKEFUN_OUTPUT_DIR=<tmp> python3 -P -s main.py` to two
  separate temp dirs: byte-identical entry.txt, no trailing newline.
- Gate check: 132 characters (limit 180), single line, closes with ★☆☆☆☆.
- Negative tests: the guard rejects blank text, >180 characters, multi-line
  text, a missing star rating, and >25 words, exiting 1 with a reason.
- Kit verified: every file's sha256 matches kit.json, including
  cli/makefun.mjs.
