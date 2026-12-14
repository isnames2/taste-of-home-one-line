#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick.

Writes one home recipe line to /output/entry.txt: a dish and the single
trick that makes it taste like home.
"""

import os

ENTRY = (
    "Grandma's chicken soup: simmer the bones until the whole house smells "
    "like a hug, then splash in vinegar \u2014 the acid wakes up every "
    "flavour that was hiding."
)


def main() -> None:
    # Gate: one line, 1-200 characters, not only whitespace.
    lines = ENTRY.splitlines()
    if len(lines) != 1:
        raise SystemExit("entry must be a single line")
    if not (1 <= len(ENTRY) <= 200):
        raise SystemExit(f"entry is {len(ENTRY)} chars, must be 1-200")
    if not ENTRY.strip():
        raise SystemExit("entry must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
