"""Grandma's one-line text, at most 120 characters."""

import os

PARTS = [
    "Hello dear, Grandma here.",
    "I pressed the heart 14 times.",
    "Soup's ready: bring containers, that nice friend can carry them.",
]


def text() -> str:
    # One line, inside the 120-character cap, no stray whitespace: the
    # joke has to survive being pasted into a single text bubble.
    message = " ".join(PARTS)
    assert len(message) <= 120, len(message)
    assert message == message.strip() and "\n" not in message
    assert message.endswith(".")
    return message


def main() -> None:
    message = text()
    out_dir = "/output" if os.path.isdir("/output") else os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(message + "\n")
    print(message)


if __name__ == "__main__":
    main()
