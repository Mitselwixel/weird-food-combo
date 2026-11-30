#!/usr/bin/env python3
"""Weird Food Combo - one-line entry writer.

Writes the entry to /output/entry.txt, deterministically.
Python 3.13, standard library only, no network access.

Revision: the entry is validated before writing (1-199 characters,
not whitespace-only, single line, no trailing newline), written
atomically via a temporary file plus os.replace, and verified by
reading the file back and comparing it byte-for-byte with the entry.
"""

import hashlib
import os
import tempfile
from pathlib import Path

ENTRY = "Banana slices fried in soy sauce and honey: the salt makes the sweet louder, the heat makes it caramel, and breakfast finally admits it wanted to be dessert."

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"

MIN_LENGTH = 1
MAX_LENGTH = 199


def validate_entry(entry: str) -> bytes:
    """Validate the entry and return its UTF-8 bytes.

    The bounty requires a single line of 1-199 characters. Anything
    outside that range, whitespace-only, multi-line, or ending in a
    newline is a bug in the entry, not something to write silently.
    """
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    if not (MIN_LENGTH <= len(entry) <= MAX_LENGTH):
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(entry)}"
        )
    if not entry.strip():
        raise ValueError("entry must not be whitespace-only")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line (no newline)")
    data = entry.encode("utf-8")
    if data != entry.encode("utf-8"):
        raise ValueError("entry is not stable under UTF-8 encoding")
    return data


def write_atomically(path: Path, data: bytes) -> None:
    """Write data to path atomically and verify it by reading back.

    Writes to a temporary file in the same directory, flushes and
    fsyncs it, sets mode 0644, then moves it into place with
    os.replace so /output/entry.txt is never left half-written.
    Afterwards the file is read back and must match exactly.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(
        prefix=".entry-", suffix=".tmp", dir=str(path.parent)
    )
    tmp_path = Path(tmp_name)
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, path)
    except BaseException:
        tmp_path.unlink(missing_ok=True)
        raise
    read_back = path.read_bytes()
    if read_back != data:
        raise RuntimeError(
            "read-back verification failed: /output/entry.txt does "
            "not match the entry"
        )
    os.chmod(path, 0o644)


def main() -> None:
    data = validate_entry(ENTRY)
    write_atomically(OUTPUT_FILE, data)
    print(f"Wrote {len(data)} bytes to {OUTPUT_FILE}")
    print(f"sha256: {hashlib.sha256(data).hexdigest()}")


if __name__ == "__main__":
    main()
