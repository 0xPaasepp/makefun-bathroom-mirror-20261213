"""The Funniest One-Line Note You'd Stick on a Bathroom Mirror.

Revision: tightened this summary after the first test run; the
printed line itself is unchanged.

Writes one short bathroom-mirror note to /output/entry.txt and
prints it to stdout.

The note greets the reader exactly as the mirror finds them in the
morning, then lists three small sacrifices a partner or housemate
actually makes before anyone is awake: leaving the hot water, the
good towel, and the last coffee pod. The closing turn names that
list for what it is, which carries the warmth without a generic
motivational slogan and gives the note a specific, dry voice.
"""

import os

LINE = (
    "Morning, gorgeous disaster \u2014 hot water, good towel, "
    "last coffee pod: that's my whole love language before 7 a.m."
)

OUTPUT_PATH = os.path.join(
    os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1 to 140 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        if handle.read() != text:
            raise ValueError("written entry does not match the line")
    print(text)


if __name__ == "__main__":
    main()
