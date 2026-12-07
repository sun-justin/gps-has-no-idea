# SPDX-License-Identifier: MIT
"""Entry for make.fun bounty: The GPS Has No Idea Where You Are.

Writes exactly one joke line, in the voice of a GPS unit speaking to a
driver who is completely lost, to /output/entry.txt.
Standard library only.
"""

import os

JOKE = (
    "You have arrived at your destination. "
    "I have no idea where this is, but congratulations, we made it."
)


def main() -> None:
    # Self-check against the sealed gate: UTF-8 text, 1-200 characters,
    # not only white space, a single spoken line.
    text = JOKE.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
