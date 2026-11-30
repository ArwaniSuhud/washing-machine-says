#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say.

Writes one first-person line, in the washing machine's voice, to
/output/entry.txt. Deterministic: the same bytes on every run.
"""

import os
from pathlib import Path

ENTRY = (
    "I have eaten exactly one of every sock you own, spun your whites grey, "
    "and held your spare change hostage in my filter for nine years \u2014 "
    "and you still call the dryer the reliable one."
)

# The gate allows 1-280 characters; fail loudly instead of shipping an
# invalid entry.
assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars"


def main() -> None:
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
