#!/usr/bin/env python3
"""Entry program: write the defense of a weird food combo to /output/entry.txt.

One line, 157 characters (verified by local test, 30 Nov 2026), defending
banana slices fried in soy sauce and honey: salt makes the sweet louder,
heat turns it to caramel. A real flavor argument, not a stunt — the combo is
genuinely strange, the reasons are concrete (salt amplifies sweet,
caramelization), and the closer lands the joke. Standard library only,
no network, fully deterministic.
"""
import os

LINE = (
    "Banana slices fried in soy sauce and honey: the salt makes the sweet "
    "louder, the heat makes it caramel, and breakfast finally admits it "
    "wanted to be dessert."
)


def main():
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 199, "entry must be 1-199 characters"
    os.makedirs("/output", exist_ok=True)
    path = os.path.join("/output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
