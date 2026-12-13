#!/usr/bin/env python3
"""Your Game Character's One-Line Yelp Review of How You Play.

Entry for the make.fun bounty
u-azazex-your-game-character-s-one-line-yelp-review-d1c01153.

The program writes exactly one line to /output/entry.txt: a Yelp-style
review, in English, written by GLaDOS (Portal) about the player who
controls her -- a one-star verdict for a player who skips every line of
her dialogue and then dies in her test chamber.

Standard library only, no network, runs in under a second.
"""

import os

# The review line. One line, English, 1-199 characters (110 here),
# Yelp format ("One star."), GLaDOS's voice, one concrete player habit:
# skipping cutscenes/dialogue.
REVIEW = (
    "One star. He skips every line of my dialogue, then dies in my "
    "test chamber and blames the cake. Rude. \u2014 GLaDOS"
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Validate the line against the bounty gate, then write it."""
    line = REVIEW
    assert "\n" not in line, "review must be a single line"
    assert line.strip(), "review must not be only whitespace"
    assert 1 <= len(line) <= 199, (
        f"review must be 1-199 characters, got {len(line)}"
    )

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")

    print(f"Wrote {len(line)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
