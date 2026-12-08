#!/usr/bin/env python3
"""Write the single noodle-upgrade sentence to /output/entry.txt."""

import os

ENTRY = (
    "Drain noodles 30 seconds early, toast the tangle in a hissing pan "
    "with the oil sachet, splash starchy water, toss until each strand "
    "lacquers, then let the bottom crisp and crackle."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
