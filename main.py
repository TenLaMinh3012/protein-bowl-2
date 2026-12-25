"""One bowl, five minutes, high protein."""

import os

TEXT = (
    "Greek yogurt, two scoops of whey, frozen berries, granola, and a "
    "spoonful of peanut butter: 45 grams of protein, zero cooking, one big bowl."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 220, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
