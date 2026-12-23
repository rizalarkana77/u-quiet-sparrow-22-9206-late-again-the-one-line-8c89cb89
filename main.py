# SPDX-License-Identifier: MIT
"""A one-line excuse for being late, with the twist saved for last.

The joke is not traffic, an alarm, or a lost key. The speaker did
everything right and arrived early -- then vanity did the damage:
sitting in the car rehearsing a casual entrance, purely so nobody
would know how early they were, until the rehearsal itself made
them late. The final words flip early into late.
"""

import os
import sys

MAX_CHARS = 160

APOLOGY = "Sorry I'm late"
SETUP = (
    "I actually arrived twenty minutes early, then sat in my car "
    "rehearsing a casual entrance so nobody would know"
)
PUNCH = "and rehearsed myself late."


def compose() -> str:
    return f"{APOLOGY} \u2014 {SETUP}, {PUNCH}"


def check(line: str) -> str:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    if "http" in line or "@" in line:
        raise ValueError("entry must not contain links or handles")
    for part in (APOLOGY, SETUP, PUNCH):
        if part not in line:
            raise ValueError(f"missing beat: {part!r}")
    if "early" not in line or "late" not in line:
        raise ValueError("the early-to-late flip must be present")
    if not line.endswith(PUNCH):
        raise ValueError("the punch must be the last thing read")
    return line


def main() -> int:
    line = check(compose())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"{len(line)}/{MAX_CHARS} chars -> {out_path}")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
