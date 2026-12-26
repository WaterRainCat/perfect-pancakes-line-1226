#!/usr/bin/env python3
"""Write a one-line pancake recipe to /output/entry.txt."""

import os

ENTRY = (
    "Mix 1 cup flour, ½ tsp soda, ½ tsp salt, 1 T sugar, ¾ cup "
    "buttermilk, 1 yolk (lumpy ok); rest 10min, fold in soft-peak "
    "white, fry ¼-cup scoops in butter, med-low, till bubbles hold; "
    "flip once, 1 min."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
