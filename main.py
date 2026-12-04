#!/usr/bin/env python3
"""One-Star Review, Written by the Cat -- Akun 2, v2.

A house cat's one-star review of its owner's work-from-home setup.
Opens with the star rating, states the outage with a precise time,
blames the wrong suspect, then lands the punch: the cat was on the
router all along, doing its job. Gate: 1-130 characters, ~20 words.
"""
import os

RATING = "\u2605\u2606\u2606\u2606\u2606"  # one filled star, four empty
OUTAGE_TIME = "9:03"
MAX_CHARS = 130  # gate: entry.txt must be 1-130 characters


def build_line():
    return (
        "%s The Wi-Fi died at %s. He blamed the cat. "
        "I was asleep on the router, doing my job." % (RATING, OUTAGE_TIME)
    )


def main():
    line = build_line()
    assert 1 <= len(line) <= MAX_CHARS, "entry length outside the gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
