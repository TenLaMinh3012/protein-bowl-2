"""High-protein bowl in five minutes, one line."""

import os

# Yogurt base, whey, berries, crunch, peanut-butter finish.
BASE = "Greek yogurt, two scoops of whey, frozen berries, granola,"
FINISH = "and a spoonful of peanut butter:"
PAYOFF = "45 grams of protein, zero cooking, one big bowl."
LIMIT = 220


def build_line() -> str:
    beats = [BASE, FINISH, PAYOFF]
    return " ".join(beats).strip()


def check(line: str) -> None:
    assert line, "line must not be empty"
    assert len(line) <= LIMIT, len(line)
    assert "\n" not in line


def emit(line: str) -> None:
    os.makedirs("/output", exist_ok=True)
    target = os.path.join("/output", "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    recipe = build_line()
    check(recipe)
    emit(recipe)
