#!/usr/bin/env python3
"""Weird Food Combo - one-line entry writer.

Writes the entry to /output/entry.txt, deterministically.
Python 3.13, standard library only, no network access.
"""

import hashlib
import os
from pathlib import Path

ENTRY = "Banana slices fried in soy sauce and honey: the salt makes the sweet louder, the heat makes it caramel, and breakfast finally admits it wanted to be dessert."

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    data = ENTRY.encode("utf-8")
    OUTPUT_FILE.write_bytes(data)
    os.chmod(OUTPUT_FILE, 0o644)
    print(f"Wrote {len(data)} bytes to {OUTPUT_FILE}")
    print(f"sha256: {hashlib.sha256(data).hexdigest()}")


if __name__ == "__main__":
    main()
