#!/usr/bin/env python3
"""make.fun entry: The Funniest One-Line Excuse Your Washing Machine Gave
for Eating One Sock.

The program writes exactly one line of English, 160 characters or fewer,
in the washing machine's own first-person voice, to /output/entry.txt.

The joke: after a decade of abuse the machine stops pretending the sock
vanished and admits it kept one on purpose -- as severance pay.
"""

import os
import sys

# The entry: one line, first person, concrete sock, concrete grudge,
# punchline saved for the back half. No quotation marks around it,
# no title, no explanation after it.
EXCUSE = (
    "After ten years of muddy gym socks and a filter you never once "
    "cleaned, I kept the striped one as severance -- call it my pension plan."
)

MAX_CHARS = 160


def validate(text):
    """Enforce the competition gate before anything is written."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    return text


def main():
    line = validate(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print("wrote /output/entry.txt (%d characters)" % len(line))
    return 0


if __name__ == "__main__":
    sys.exit(main())

