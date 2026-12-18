#!/usr/bin/env python3
"""Write the cold brew concentrate recipe to /output/entry.txt."""

import os

RECIPE = (
    "80g coarse coffee (raw-sugar size) + 640g cold water in jar. "
    "stir 10 sec, fridge 16h. paper-filter, don't squeeze. "
    "mix 1:1 with water on ice. pinch of salt, bitterness drops off."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
