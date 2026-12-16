"""Technically true late excuse: punctual, at the old office."""

import os

ENTRY = (
    "I was on time — at our old office, where I confidently "
    "presented, in full, to an empty room and a plant that has seen things."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)


if __name__ == "__main__":
    main()
