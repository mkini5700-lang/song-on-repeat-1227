#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""One More Chance to Stay — the song on repeat the longest.

One line only: the song title, how long it has been looping, and
the moment that earns another replay. Nick Drake's "Pink Moon"
lasts 2:06, shorter than a cup of tea needs to steep, so the
replay is never really a decision -- each loop buys the night one
more chance to stay. Winner of a blind 12-variant tournament
(TOURNAMENT.md) over Avril 14th and Fake Empire. Final: 152 chars.

Output contract (harness program/v1): the line goes to entry.txt
inside $MAKEFUN_OUTPUT_DIR, falling back to $OUTPUT_DIR, then
/output, written fresh with mode 0644 so the grader can read it
regardless of umask. It is also printed to stdout.
Standard library only, no network, no input, deterministic.
"""

import os
import re
import sys
from pathlib import Path

LINE = (
    "Nick Drake's 'Pink Moon,' on repeat every winter since 2019: "
    "2:06, gone before my tea steeps, so I replay it and give the "
    "night one more chance to stay."
)

MIN_CHARS = 1
MAX_CHARS = 200
FORBIDDEN = re.compile(r"https?://|www\.|@\w", re.IGNORECASE)


def validate(line: str) -> None:
    """Raise ValueError unless line fits the bounty format."""
    if line != line.strip() or not line:
        raise ValueError("entry must be non-empty with no surrounding space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} chars, allowed {MIN_CHARS}-{MAX_CHARS}"
        )
    if FORBIDDEN.search(line):
        raise ValueError("entry must not contain links or handles")


def resolve_output_dir(env: dict) -> Path:
    """MAKEFUN_OUTPUT_DIR wins, then OUTPUT_DIR, then /output."""
    for key in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        chosen = env.get(key, "").strip()
        if chosen:
            return Path(chosen).expanduser()
    return Path("/output")


def main() -> int:
    try:
        validate(LINE)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    destination = resolve_output_dir(os.environ)
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    target.chmod(0o644)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
