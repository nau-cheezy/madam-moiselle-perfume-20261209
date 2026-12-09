#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume - make.fun bounty entry.

Writes the DIY perfume recipe to $MAKEFUN_OUTPUT_DIR/entry.txt
and prints it to stdout.
"""

import os
import sys

ENTRY = "How to Make Madam Moiselle Perfume: You need 10 ml perfumer's alcohol, 5 ml jojoba oil, 8 drops jasmine absolute, 5 drops rose otto, 4 drops ylang-ylang, 3 drops sandalwood, 2 drops vanilla extract, and a 30 ml amber glass spray bottle. Pour the alcohol into the bottle, add the essential oils one by one and swirl gently after each, then add the jojoba oil and vanilla. Cap the bottle, shake for 30 seconds, and leave it in a cool, dark place for 48 hours so the notes blend. Strain it if needed, then spray on your pulse points \u2014 the soft floral scent lasts 4\u20136 hours."

# Bounty limit: the recipe must fit in 900 characters.
MAX_CHARS = 900


def main() -> int:
    if len(ENTRY) > MAX_CHARS:
        sys.stderr.write(
            "ERROR: entry is %d characters, over the %d-character limit\n"
            % (len(ENTRY), MAX_CHARS)
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    sys.stdout.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
