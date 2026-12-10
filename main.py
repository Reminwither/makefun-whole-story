#!/usr/bin/env python3
"""Write the "One Line, One Whole Story" competition entry to disk.

Contract
--------
* Exactly one line of text is emitted, with no trailing newline.
* The destination is ``$MAKEFUN_OUTPUT_DIR/entry.txt``; when the environment
  variable is unset or empty, it defaults to ``/output/entry.txt``.
* The output directory is created if it does not already exist.
* The text is UTF-8 and must stay within the 240-character entry cap.

The entry is a complete micro-story in a single sentence: a keeper ends a
forty-year watch, and the fleet answers the gesture in kind.
"""

from __future__ import annotations

import os
from pathlib import Path

#: The competition entry. One sentence; keep it under 240 characters.
ENTRY_TEXT = (
    "On his last day, the lighthouse keeper switched off the light he'd tended "
    "for forty years — and the ships, one by one, lit their lamps for him."
)

#: Maximum allowed entry length, in characters.
MAX_CHARS = 240

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"


def resolve_output_path() -> Path:
    """Return the destination path for the entry file."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    return Path(output_dir) / OUTPUT_FILENAME


def write_entry(path: Path, text: str = ENTRY_TEXT) -> None:
    """Write ``text`` verbatim to ``path``, creating parent dirs as needed."""
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))


def main() -> None:
    write_entry(resolve_output_path())


if __name__ == "__main__":
    main()
