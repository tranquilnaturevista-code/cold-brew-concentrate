#!/usr/bin/env python3
"""The 3-Minute Barista Cold Brew Concentrate Formula.

Entry for the make.fun bounty
u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.

Writes one short cold brew concentrate recipe to entry.txt in the
output directory: $MAKEFUN_OUTPUT_DIR when the runner sets it,
otherwise /output. Deterministic, standard library only.

The recipe packs the five required elements into the 180-character
cap: exact grams of coffee and water with the brew ratio, a coarse
grind cue a beginner can picture, an exact steep time and place, a
paper-strain step, one anti-bitterness secret (never squeeze the
grounds, which pushes bitter fines into the cup), and an exact
dilution ratio for serving over ice.
"""

import os

LINE = (
    "Jar: 100g medium-roast coffee, coarse like sea salt, + 500g cold "
    "water (1:5). Stir, lid on, steep 16h on counter. Paper-strain; "
    "secret: don't squeeze grounds. Dilute 1:2 over ice."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
