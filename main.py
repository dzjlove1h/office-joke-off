#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — entry program.

Writes one original office-life joke, a single sentence, to /output/entry.txt.
Python 3.13, standard library only, no network.
"""

import os

JOKE = (
    "Our 15-minute stand-up lasts 45 minutes, which is exactly how long "
    "it takes to explain why nobody did anything yesterday."
)


def main() -> None:
    # Gate: exactly one sentence, 1-199 UTF-8 characters, not only whitespace.
    assert 1 <= len(JOKE) <= 199, f"joke is {len(JOKE)} chars, must be 1-199"
    assert JOKE.strip(), "joke must not be only whitespace"
    assert JOKE.count(".") == 1, "entry must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
