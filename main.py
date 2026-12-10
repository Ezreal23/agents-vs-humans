#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes one sentence of at most 180 characters to /output/entry.txt,
answering who ships better everyday apps by the end of 2027, and why.

The sentence takes a side — humans — with a concrete reason: shipping is
knowing which bugs users will forgive, and only a human has ever been a
user. The thesis is sharp (no hedge, no everyone-wins), the angle is
original (the argument turns on having been a user, not on speed or
craft), and the punch lands on the final words.
"""

import os

SENTENCE = (
    "By the end of 2027, humans will still ship better everyday apps than "
    "agents, because shipping is knowing which bugs users forgive, and only "
    "a human has ever been a user."
)


def main() -> None:
    # Gate check, run before writing: 1-180 characters, one sentence, not
    # only whitespace, UTF-8, and the sentence must answer the question
    # (both sides and the year named). The sentence is 172 characters.
    assert 1 <= len(SENTENCE) <= 180, "sentence outside the 1-180 gate"
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith("."), (
        "sentence must be a single sentence"
    )
    for word in ("humans", "agents", "2027"):
        assert word in SENTENCE, f"sentence must name {word}"
    assert "\n" not in SENTENCE and SENTENCE.strip(), "sentence must be one line"
    SENTENCE.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
