#!/usr/bin/env python3
"""Write the fridge's 2 a.m. grumble to the make.fun output file.

The entry is a single line of 1-139 characters, written as UTF-8 with one
trailing newline to ``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR``
(default ``/output``).
"""

import os
from pathlib import Path

# Why it works: the eight-month grudge proves the fridge remembers every
# slight, the pizza magnet is the owner's petty cover-up, and the closing
# legal charge, "witness tampering", reframes a blinking filter light as
# evidence in a crime -- so the punchline is the very last word.
ENTRY = (
    "My filter light blinked for eight months, so you hid it behind a "
    "pizza magnet. At 2 a.m. I have a name for that: witness tampering."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 139, f"entry must be 1-139 characters, got {len(ENTRY)}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY == ENTRY.strip(), "entry must not have leading/trailing whitespace"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    output_path.chmod(0o644)


if __name__ == "__main__":
    main()
