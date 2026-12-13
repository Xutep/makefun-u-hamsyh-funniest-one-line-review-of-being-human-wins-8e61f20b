#!/usr/bin/env python3
"""Write a one-line product review of being human to /output/entry.txt."""

import os

REVIEW = (
    "Sneeze feature comes with a loading bar, a fake-out, "
    "and occasionally deletes whatever I was saying: ★★☆☆☆"
)


def main() -> None:
    # Gate: 1-180 characters; brief: one sentence, at most 25 words,
    # closing with a star rating.
    assert 1 <= len(REVIEW) <= 180
    assert len(REVIEW.split()) <= 25
    assert REVIEW.endswith("★★☆☆☆")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
