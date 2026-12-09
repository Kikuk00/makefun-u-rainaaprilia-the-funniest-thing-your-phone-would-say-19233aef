#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say.

Writes one funny line, in the phone's own voice, to /output/entry.txt.
Standard library only; deterministic.
"""

import os

# The line is built from two named parts: the setup contrasts the phone's
# low battery with the owner's low sleep, and the punchline turns the
# blame around onto the owner for not charging it since Tuesday.
SETUP = "I'm at 2% battery, you're at 2% sleep, and somehow I'm the one "

PUNCHLINE = (
    "apologizing for dying first \u2014 you haven't plugged me in since Tuesday."
)

ENTRY = SETUP + PUNCHLINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
