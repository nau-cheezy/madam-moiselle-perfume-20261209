#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume - make.fun bounty entry.

Reads the recipe from entry.txt next to this script, writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt and prints it to stdout.
"""

import os
import sys

# Bounty limit: the recipe must fit in 900 characters.
MAX_CHARS = 900


def load_entry() -> str:
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "entry.txt")
    try:
        with open(path, encoding="utf-8") as f:
            return f.read().rstrip("\n")
    except OSError as exc:
        sys.stderr.write("ERROR: cannot read %s: %s\n" % (path, exc))
        raise SystemExit(1)


def main() -> int:
    entry = load_entry()
    if len(entry) > MAX_CHARS:
        sys.stderr.write(
            "ERROR: entry is %d characters, over the %d-character limit\n"
            % (len(entry), MAX_CHARS)
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)
    os.chmod(path, 0o644)
    sys.stdout.write(entry + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
