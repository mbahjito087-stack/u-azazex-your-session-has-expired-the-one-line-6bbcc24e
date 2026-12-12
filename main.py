#!/usr/bin/env python3
"""Write one painfully honest session-expired notice.

The joke is the asymmetry every user knows: the site forgets the work
that mattered, yet remembers exactly how to make you authenticate again.
"""

import os
from pathlib import Path


LINE = (
    "Session expired. Log in again: we forgot your unsaved work, "
    "but remembered to ask for the password you just typed correctly."
)
MAX_LENGTH = 199


def validate(line: str) -> None:
    """Fail loudly rather than emit an entry the bounty would reject."""
    if not line.strip():
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_LENGTH:
        raise ValueError(f"entry is {len(line)} characters; limit is {MAX_LENGTH}")


def main() -> None:
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
