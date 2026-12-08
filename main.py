#!/usr/bin/env python3
"""Write the single noodle-upgrade sentence to /output/entry.txt."""

import os

ENTRY = (
    "Whisk a teaspoon of gelatin into hot noodle water, stir it into "
    "foaming brown butter, then toss the noodles until every strand "
    "turns nutty, glossy and lip-coating like tonkotsu."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
