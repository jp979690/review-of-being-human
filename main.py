"""Write a one-sentence product review of being human.

A single sentence of at most 25 words and 180 characters, closing
with a star rating, as a disappointed customer would leave it.
Revised after a first run to keep it one sentence under 25 words.
"""

import os

LINE = (
    "Great graphics and the food is excellent, but sleep is "
    "paywalled, knees expire early, and every update adds back "
    "pain — ★★☆☆☆"
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 180


def main() -> None:
    line = " ".join(LINE.split())
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    assert len(line.split()) <= 25, len(line.split())
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")


if __name__ == "__main__":
    main()
