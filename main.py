"""Write the 2 AM smart-fridge excuse to /output/entry.txt.

Entry for the make.fun bounty "The 2 AM Fridge Excuse": one line,
at most 15 words, from a smart fridge with no snacks left.
"""

import os

LINE = "Your snack subscription lapsed at 2 a.m.; I'm legally just a very cold cupboard."
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Validate the line against the gate, then write it as one line."""
    assert 1 <= len(LINE) <= 100, "keep the fridge note within a hundred characters"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    words = len(LINE.split())
    assert words <= 15, f"entry must be at most 15 words, got {words}"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
