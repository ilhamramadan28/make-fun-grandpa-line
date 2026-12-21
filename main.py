#!/usr/bin/env python3
"""Grandpa's Funniest One-Liner — two texts, one treasure hunt."""
import os

ENTRY = (
    "9:02 AM: I hid your birthday $20 somewhere safe so I wouldn't forget it. "
    "9:03 AM: Good news — it's now a treasure hunt, and we're a team. Love, Grandpa"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry length {len(text)} outside 1-200"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
