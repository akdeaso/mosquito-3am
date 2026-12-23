#!/usr/bin/env python3
"""Strike Two at the Bedside Lamp — a one-line make.fun entry.

Writes the entry line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR if set, otherwise /output) and prints it.
"""

import os
from pathlib import Path

ENTRY = (
    "3:04, bedside lamp: you slapped her pillow at my buzz; "
    "I bit your knuckle, she said, 'Strike two.'"
)


ANCHORS = ("3:04", "bedside lamp", "knuckle")


def audit(line: str) -> None:
    """Fail loudly if the entry line breaks any competition constraint."""
    problems = []
    if not 1 <= len(line) <= 100:
        problems.append(f"length {len(line)} is outside 1-100")
    if "\n" in line or "\r" in line:
        problems.append("line contains a line break")
    if not line.isascii():
        problems.append("line contains non-ASCII characters")
    if line != line.strip():
        problems.append("line has leading or trailing whitespace")
    for anchor in ANCHORS:
        if anchor not in line:
            problems.append(f"missing anchor {anchor!r}")
    if problems:
        raise SystemExit("entry audit failed: " + "; ".join(problems))


def main() -> None:
    audit(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
