#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

A program that writes one line (at most 199 characters): the review
a cat would write about its human's life choices, in the cat's voice.

Run:  python3 main.py
Writes: /output/entry.txt (or $OUTPUT_DIR/entry.txt when set)
"""

import os

# The review, in the cat's own voice: career, hours, money and
# relationships all judged by feline priorities — food, sunbeams,
# sleep. The chain of sacrifices escalates, and the punch lands on
# the cat's own priority: the tin, opened late, still expecting praise.
REVIEW = (
    "He gave up sleep for a job, the job for rent, and the rent for a "
    "flat with no sunbeam — and still expects applause for opening "
    "the tin late."
)


def main() -> None:
    text = REVIEW.strip()
    assert 1 <= len(text) <= 199, f"entry is {len(text)} chars, must be 1-199"
    assert text == text.strip() and "\n" not in text, "entry must be one line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
