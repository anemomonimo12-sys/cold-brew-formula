"""Write one short cold brew concentrate recipe to /output/entry.txt."""

import os

RECIPE = (
    "Stir 100g medium-roast coffee (coarse, breadcrumbs) into 800g cold "
    "filtered water (1:8) in a jar. Cover, fridge 16h. Paper-strain; 0.5g "
    "salt tames bitterness. Dilute 1:1 to serve."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(RECIPE)


if __name__ == "__main__":
    main()
