#!/usr/bin/env python3
"""Name the Final Boss — make.fun entry.

Writes the winning boss name to /output/entry.txt.
Deterministic, no network, no input files, no dependencies.
"""

import os

ENTRY = "The Drowned Arbiter"
# The gate wants 1 to 60 characters, not only whitespace: this name is
# 19 characters with no trailing newline, so it is written verbatim.


def main() -> None:
    # Enforce the gate before writing: 1 to 60 characters, not whitespace only.
    assert 1 <= len(ENTRY) <= 60 and ENTRY.strip(), "entry fails the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
