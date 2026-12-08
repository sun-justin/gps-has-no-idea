# SPDX-License-Identifier: MIT
"""make.fun entry: The GPS Has No Idea Where You Are.

Writes exactly one joke line -- a single line of dialogue in the voice of a
GPS unit speaking to a driver who is completely lost -- to
/output/entry.txt.

The joke (v2): the unit never drops its calm instruction voice. It has run
out of map, so it navigates by the only landmark it has left: a cow, which
is moving. The laugh comes from the situation itself -- cheerful confidence
in the face of being completely lost -- not from a generic recalculating gag.

Standard library only. No network, no secrets, no dependencies.
"""

import os

JOKE = (
    "In 200 metres, turn left at the cow. "
    "It is the only landmark I have left, and it is moving."
)

OUTPUT_PATH = "/output/entry.txt"

# The sealed gate: /output/entry.txt must be UTF-8 text of 1-200
# characters, not only white space.
MIN_LENGTH = 1
MAX_LENGTH = 200


def validate(text: str) -> str:
    """Return the entry text after checking it against the gate."""
    entry = text.strip()
    if not (MIN_LENGTH <= len(entry) <= MAX_LENGTH):
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(entry)}"
        )
    if not entry:
        raise ValueError("entry must not be empty or only white space")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != text:
        raise ValueError("entry must have no leading or trailing white space")
    return entry


def verify_written(entry: str) -> None:
    """Round-trip check: what was written is exactly the gated text."""
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != entry:
        raise ValueError("written entry differs from gated text")


def write_entry() -> str:
    """Validate the joke, write it to /output/entry.txt, verify the write."""
    entry = validate(JOKE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(entry)
    verify_written(entry)
    return entry


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
