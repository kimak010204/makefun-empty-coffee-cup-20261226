#!/usr/bin/env python3
"""Write one text message from an empty desk mug at 3 PM."""

import os
from pathlib import Path

ENTRY = (
    "hey, it's 3pm and i've been empty since noon. refill me? "
    "if i had hands i'd do it myself — all i've got is a handle "
    "and abandonment issues."
)


def main() -> None:
    # Gate hardening: one non-empty line, within the 160-character limit.
    assert ENTRY.strip() and "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} characters"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
