#!/usr/bin/env python3
"""Weird Food Combo R2 — one-line defense of a strange food pairing.

Deterministic, standard library only. Writes the entry line to
/output/entry.txt and self-checks the gate: 1-199 characters, one line,
UTF-8, not whitespace-only. After writing, the file is read back and
verified byte-for-byte so a truncated or altered write cannot slip
through unnoticed.
"""

from pathlib import Path

MAX_LEN = 199
MIN_LEN = 1

ENTRY = "Crinkle fries dunked in a vanilla milkshake: the salt sharpens the sweet, the hot crunch meets the cold cream, and suddenly dessert and dinner call a truce on my tongue."

OUTPUT = Path("/output/entry.txt")


def validate(line: str) -> None:
    """Gate checks: length, single line, UTF-8, not whitespace-only."""
    if not MIN_LEN <= len(line) <= MAX_LEN:
        raise SystemExit(f"entry length {len(line)} outside {MIN_LEN}-{MAX_LEN}")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if not line.strip():
        raise SystemExit("entry must not be whitespace-only")
    line.encode("utf-8")


def main() -> None:
    validate(ENTRY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")
    OUTPUT.chmod(0o644)
    # Read-back verification: the file must hold exactly the entry.
    written = OUTPUT.read_text(encoding="utf-8")
    if written != ENTRY:
        raise SystemExit("read-back mismatch: /output/entry.txt differs from ENTRY")
    validate(written)
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")
    print("read-back verified: OK")


if __name__ == "__main__":
    main()
