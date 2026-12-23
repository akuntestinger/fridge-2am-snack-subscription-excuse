"""Write the 2 AM smart-fridge excuse to /output/entry.txt.

Entry for the make.fun bounty "The 2 AM Fridge Excuse": one line,
at most 15 words, from a smart fridge with no snacks left.
"""

import os

LINE = "Your snack subscription lapsed at 2 a.m.; I'm legally just a very cold cupboard."
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Validate the line against the gate, then write it as one line."""
    assert 1 <= len(LINE) <= 100, "entry must be 1-100 characters"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert len(LINE.split()) <= 15, "entry must be at most 15 words"

    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
