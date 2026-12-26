#!/usr/bin/env python3
"""Write the entry to /output/entry.txt."""

import os

ENTRY = (
    "Per the two drops left at 9:04: the pot is technically not empty, so brewing is technically not your job. "
    "Brew fresh anyway — or both drops testify."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
