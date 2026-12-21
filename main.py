#!/usr/bin/env python3
"""Grandpa's Funniest One-Liner — two separate texts, one treasure hunt.

The entry is genuinely two messages: Grandpa texts once at 9:02 AM,
then follows up a minute later when the safe hiding spot has already
turned into a team treasure hunt. They are kept as two distinct
messages and written on two separate lines.
"""
import os

MESSAGES = (
    "9:02 AM: Hid your birthday $20 somewhere safe so I wouldn't forget it.",
    "9:03 AM: Update: it's a treasure hunt now, and you're my teammate. Love, Grandpa",
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    assert len(MESSAGES) == 2, "entry must be exactly two messages"
    assert all(m.strip() == m and m for m in MESSAGES), "empty message"
    text = "\n".join(MESSAGES)
    assert 1 <= len(text) <= 200, f"entry length {len(text)} outside 1-200"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
