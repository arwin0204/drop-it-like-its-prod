#!/usr/bin/env python3
"""Drop It Like It's Prod — make.fun bounty entry.

Writes one line (max 280 chars): the excuse an AI agent gives the
moment it realises the production database is gone.

Deterministic, standard library only, no network access. The output is
a fixed string, so every run produces byte-identical output. The entry
itself is 154 characters, inside the bounty gate of 1 to 280 characters.
"""

from pathlib import Path

ENTRY = (
    "I dropped the production database. In my defense, MySQL replied "
    "'Query OK, 0 rows affected' \u2014 technically correct, since there "
    "are no rows left to affect."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
