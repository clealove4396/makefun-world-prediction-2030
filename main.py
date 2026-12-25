"""Entry for: Funniest One-Line World Prediction for 2030

Writes the one-line entry to /output/entry.txt (140 of at most 180 characters).
Falls back to ./output/entry.txt only where /output cannot be created (local runs).
"""

import os

ENTRY = (
    'In 2030, couples will argue through AI assistants, which will apologise to each other and book a restaurant neither human wanted at 7 p.m.'
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = os.path.join("/output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
