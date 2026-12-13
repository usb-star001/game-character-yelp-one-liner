"""Writes the game character's one-line Yelp review to /output/entry.txt.

The review runs 144 characters: one star for a player who skipped the
death cutscene and then asked who the villain is, awarded to the skip
button rather than to him.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

LINE = "★☆☆☆☆ He skipped my mother's death cutscene, then asked who the villain is. I am avenging a woman he never met; the star is for the skip button."


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
