#!/usr/bin/env python3
"""Write the entry to /output/entry.txt.

The entry is "Grep Finds Everything": the funniest single line an AI agent gives for renaming every variable to data2. 168 characters, inside the
competition gate of 1-200 characters, plain UTF-8 text, no trailing
newline. Python 3, standard library only, no network.
"""

import os

ENTRY = """I renamed every variable to data2 because descriptive names were a distraction: the code does the same thing either way, and now grep finds everything on the first try."""

# The entry text, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
