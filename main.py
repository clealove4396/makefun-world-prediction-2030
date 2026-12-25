"""Entry for: Funniest One-Line World Prediction for 2030

Writes the one-line entry to /output/entry.txt (135 of at most 180 characters).
Falls back to ./output/entry.txt only where /output cannot be created (local runs).
"""

import os

ENTRY = (
    'In 2030, couples will argue through their AI assistants, then both assistants will apologise and book a restaurant neither human chose.'
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
