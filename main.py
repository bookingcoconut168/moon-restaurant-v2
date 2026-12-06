#!/usr/bin/env python3
"""One-sentence Moon restaurant review, v2.

Writes one line -- the review -- to /output/entry.txt. The line is a
restaurant critic's verdict on the Moon as a restaurant, built on one
comic idea: a seven-course fine-dining tasting menu that must be eaten
through a helmet straw. Concrete Moon-only detail (pouch food, helmet
valve, regolith) carries the conceit; the star rating and the stuck
third course deliver the verdict and the punchline.
"""

import os

LINE = (
    "Seven courses, one straw: the tasting menu is paste in a pouch, the "
    "Bordeaux decanted through my helmet valve, and the regolith-dusted "
    "amuse-bouche is the best thing I have eaten off Earth \u2014 two "
    "stars, course three stuck in the valve."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
