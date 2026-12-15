"""Technically true: arrived early, politeness ate the margin."""

import os

PARTS = [
    "Sorry I'm late",
    "I arrived at 8:55, then held the door for a delivery cart,",
    "a stroller, and a man moving a sofa",
    "being polite took the other 20 minutes.",
]

LIMIT = 180


def build_entry() -> str:
    text = PARTS[0] + " — " + PARTS[1] + " " + PARTS[2] + "; " + PARTS[3]
    if not 0 < len(text) <= LIMIT:
        raise ValueError(len(text))
    return text


def destination() -> str:
    folder = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


if __name__ == "__main__":
    entry = build_entry()
    with open(destination(), "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    print(len(entry), entry)
