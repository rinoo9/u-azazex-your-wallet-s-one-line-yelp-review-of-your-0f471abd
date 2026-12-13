#!/usr/bin/env python3
"""One exhausted wallet files a two-star review of its owner's spending."""

import os


ENTRY = (
    "★★☆☆☆ Great owner, terrible spending: came in for toothpaste, "
    "left funding a drone, three free trials, and a gym app he opens "
    "only to feel guilty."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
