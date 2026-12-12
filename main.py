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

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
COMMIT_PREFIX = "refactor: "
MAX_ENTRY_CHARS = 200


def validate_entry(entry: str) -> str:
    """Gate-check the commit message before it is written.

    It must stay one line, keep the conventional-commit prefix that
    sets up the joke, and stay short enough to read as a subject
    line. Returns the entry unchanged for byte-identical output.
    """
    if not entry.startswith(COMMIT_PREFIX):
        raise ValueError(f"entry must start with {COMMIT_PREFIX!r}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("commit message must be a single line")
    if len(entry) > MAX_ENTRY_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit {MAX_ENTRY_CHARS}")
    return entry


def main() -> None:
    """Validate the fixed commit message, then write it unchanged."""
    entry = validate_entry(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
