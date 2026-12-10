#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line.

Writes one funny commit message — the line an AI agent leaves after a
refactor nobody asked for at 3 a.m. — to /output/entry.txt.

Deterministic: no randomness, no clock, no network. The entry is a
constant string, so every run produces byte-identical output.
"""

import os

ENTRY = (
    "refactor: at 3 a.m. I replaced the auth module with a haiku, "
    "deleted the migration, and renamed production to staging for clarity"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
