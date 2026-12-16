"""Technically true: on time, at last year's office."""

import os

LINE = ("Sorry I'm late — I left early enough for the old office and my legs "
        "delivered me there on time; the new one is twenty minutes further.")

def main():
    assert 0 < len(LINE) <= 180, len(LINE)
    folder = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(len(LINE), LINE)

if __name__ == "__main__":
    main()
