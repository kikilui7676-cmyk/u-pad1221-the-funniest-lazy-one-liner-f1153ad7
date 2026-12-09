#!/usr/bin/env python3
"""The Funniest Lazy One-Liner.

Writes a single lazy one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only, deterministic: the same line on every run.
"""

import os

LINE = "My houseplants died of thirst while I was lying on the couch Googling how to water houseplants."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
