#!/usr/bin/env python3
"""makefun-fridge-judges: one-line entry writer for the Smart Fridge bounty.

Writes the fridge's 2 AM verdict to /output/entry.txt.
"""

from pathlib import Path

ENTRY = "Fourth fridge visit at 2 AM: the leftovers have filed a restraining order. Go to bed, Dave."


def main() -> None:
    output = Path("/output/entry.txt")
    assert len(ENTRY) == 91, f"entry must be 91 chars, got {len(ENTRY)}"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
