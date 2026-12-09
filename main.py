#!/usr/bin/env python3
"""Write a dog's one-line Yelp review to /output/entry.txt.

Stdlib only, no network, deterministic: the same line every run.
"""

import os

LINE = "\u2605\u2606\u2606\u2606\u2606 The vet smelled my butt and charged my human $180. I gave him my saddest eyes; he gave me a biscuit. Would not recommend \u2014 would absolutely return for biscuits."


# The gate requires one line of 1-200 characters: refuse to write anything else.
assert "\n" not in LINE and 1 <= len(LINE) <= 200, "entry line must be a single line of 1-200 characters"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
