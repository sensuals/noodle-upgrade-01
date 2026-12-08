#!/usr/bin/env python3
"""Write the single noodle-upgrade sentence to /output/entry.txt."""

import os

ENTRY = (
    "Drain the noodles, sear them in a dry hot pan until the edges "
    "crisp and crackle, then pour the broth back over for a bowl with "
    "chew, crunch and steam."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
