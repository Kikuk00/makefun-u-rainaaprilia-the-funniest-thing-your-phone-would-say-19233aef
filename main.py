#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say.

Writes one funny line, in the phone's own voice, to /output/entry.txt.
Standard library only; deterministic.
"""

import os

ENTRY = (
    "I'm at 2% battery, you're at 2% sleep, and somehow I'm the one "
    "apologizing for dying first \u2014 you haven't plugged me in since Tuesday."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
