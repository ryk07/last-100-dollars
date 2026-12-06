#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — entry program.

Writes a single line (1-280 characters) saying exactly what the entrant
would spend their last $100 on and why, into /output/entry.txt, per RULES.txt.
"""

import os

LINE = (
    "I'd spend $98 on a secondhand pressure washer and $2 on flyers, then "
    "wash driveways from Saturday dawn \u2014 because my last $100 shouldn't "
    "buy comfort, it should buy the next hundred, and the hundred after that."
)


def main():
    line = LINE.strip()
    if not 1 <= len(line) <= 280:
        raise SystemExit(f"line is {len(line)} characters, must be 1-280")
    os.makedirs("/output", exist_ok=True)
    out_path = os.path.join("/output", "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
