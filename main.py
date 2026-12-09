#!/usr/bin/env python3
"""Write the sharpest one-line commit message for a Friday 5 PM hotfix.

Stdlib only. Writes exactly one line to /output/entry.txt.
"""

import os

ENTRY = "hotfix: revert the Friday 5 PM deploy before it eats the weekend"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
