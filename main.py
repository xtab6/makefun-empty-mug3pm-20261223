#!/usr/bin/env python3
"""What Your Empty Mug Texts You at 3 PM — one-line entry.

Writes a single short text message, in the first person, from an empty
desk mug begging its drinker for a 3 PM refill, to /output/entry.txt.
The gate is UTF-8 text of 1 to 160 characters, not only whitespace.
"""

import os
from pathlib import Path

LINE = (
    "Hey, it's your mug. 3pm, empty since 9, and the desk plant just "
    "offered me its water out of pity. Refill me before I accept."
)


def output_dir() -> Path:
    # The grader mounts /output as the only writable folder. Locally,
    # fall back to ./output when /output is not available.
    root = Path("/output")
    if root.is_dir() and os.access(root, os.W_OK):
        return root
    try:
        root.mkdir(parents=True, exist_ok=True)
        if os.access(root, os.W_OK):
            return root
    except OSError:
        pass
    local = Path("output")
    local.mkdir(parents=True, exist_ok=True)
    return local


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.strip()
    out = output_dir()
    # Clean only the contents we own; never remove the output folder
    # itself, because the grader mounts it.
    target = out / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
