#!/usr/bin/env python3
"""One Line, One Excuse — entry program for the make.fun bounty
u-gendhis-one-line-one-excuse-cf344000.

The whole entry is a single funny sentence of at most 200 characters
giving an excuse for a game studio that delayed its biggest game again.
The line is written as a real studio announcement quietly falling
apart: it opens with the pleased-to-announce formula, then the same
formula turns sorry, because the console generation the game was
announced for finished before the game did, so the delay follows as
the only possible ending. It avoids the stock reasons (more polish,
more bugs, a difficult year) and lands in one breath.

Gate: /output/entry.txt must be UTF-8 text of 1-200 characters, not
only white space. This program validates the line against that gate
before writing, writes to /output/entry.txt, and only if /output
cannot be created falls back to ./output/entry.txt so a local run
still produces the artifact.
"""

from pathlib import Path
import sys

ENTRY = (
    "We're pleased to announce our biggest game is finally finished, "
    "and sorry to announce that so is the console generation it was "
    "announced for \u2014 so we're delaying it again."
)

PRIMARY = Path("/output/entry.txt")
FALLBACK = Path.cwd() / "output" / "entry.txt"


def write_entry() -> Path:
    """Write the entry to /output, falling back to ./output locally."""
    try:
        PRIMARY.parent.mkdir(parents=True, exist_ok=True)
        PRIMARY.write_text(ENTRY, encoding="utf-8")
        return PRIMARY
    except OSError:
        FALLBACK.parent.mkdir(parents=True, exist_ok=True)
        FALLBACK.write_text(ENTRY, encoding="utf-8")
        return FALLBACK


def main() -> int:
    if not (1 <= len(ENTRY) <= 200) or not ENTRY.strip():
        print(f"entry fails gate: {len(ENTRY)} characters", file=sys.stderr)
        return 1
    written = write_entry()
    print(f"wrote {len(ENTRY)} characters to {written}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
