"""Grandma's one-line text, at most 120 characters."""

import os

MESSAGE = (
    "Hello dear, Grandma here. I pressed the heart 14 times. "
    "Soup's ready: bring containers, that nice friend can carry them."
)


def text() -> str:
    # One line, inside the 120-character cap, no stray whitespace: the
    # joke has to survive being pasted into a single text bubble.
    assert len(MESSAGE) <= 120, len(MESSAGE)
    assert MESSAGE == MESSAGE.strip() and "\n" not in MESSAGE
    assert MESSAGE.endswith(".")
    return MESSAGE


if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text() + "\n")
