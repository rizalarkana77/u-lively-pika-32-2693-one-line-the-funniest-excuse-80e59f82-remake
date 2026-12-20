#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Calling in Sick (remake).

Prints the entry, validates it against every stated gate (one line,
at most 160 characters, no padding), and writes it to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` when that directory is available,
falling back to ``./output/entry.txt``. The written file is read back
and compared byte for byte so a silent write failure cannot pass.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Sorry, I can't come in today \u2014 I sneezed at the mirror and my "
    "reflection called in sick first, so legally I'm just its backup."
)

LIMIT = 160


def validate(entry: str) -> None:
    """Fail loudly if the entry breaks any competition gate."""
    if not entry:
        raise ValueError("entry is empty")
    if len(entry) > LIMIT:
        raise ValueError(f"entry is {len(entry)} chars, limit is {LIMIT}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    entry.encode("utf-8")  # raises if not encodable


def output_path() -> Path:
    """Prefer the harness output dir; fall back to a local output dir."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    if Path("/output").is_dir() and os.access("/output", os.W_OK):
        return Path("/output/entry.txt")
    return Path("output/entry.txt")


def main() -> None:
    validate(ENTRY)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = ENTRY.encode("utf-8")
    target.write_bytes(payload)
    if target.read_bytes() != payload:
        raise RuntimeError(f"read-back mismatch for {target}")
    print(ENTRY)
    print(f"({len(ENTRY)}/{LIMIT} chars, wrote {target})", file=sys.stderr)


if __name__ == "__main__":
    main()
