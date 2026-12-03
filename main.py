#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

Writes one complete classic banana cake recipe to entry.txt.

The recipe is built on one pound each of flour, butter, sugar, eggs and
very ripe bananas, with every amount in pounds and grams, mixing and
baking steps with times and temperatures, two variation ideas and three
fail-proof tips. The output is guarded to the sealed gate: UTF-8 text of
1 to 1000 characters, not only whitespace.

Usage:
    python3 main.py

The recipe is written to $MAKEFUN_OUTPUT_DIR/entry.txt when that
variable is set, otherwise to /output/entry.txt. The file is then read
back byte-for-byte and verified before the program exits.
"""

import os
import sys

RECIPE = """ONE POUND, ONE PERFECT BANANA CAKE

Heat oven to 350F (175C). Butter and flour a 9-inch (23 cm) round tin.

Mash 1 lb (450 g) black-spotted bananas. Cream 1 lb (450 g) soft butter with 1 lb (450 g) sugar until pale, 3 min. Beat in 1 lb (450 g) eggs, about 8, one at a time, then the banana and 2 tsp vanilla. Fold in 1 lb (450 g) self-raising flour, 1 tsp baking soda and 1/2 tsp salt until just mixed. Twist: 3 Tbsp sour cream folded in for a custardy, tangy crumb.

Bake 55-60 min until golden and springy, skewer clean. Cool 15 min in the tin. Slice warm: buttery, banana-scented, impossibly moist.

Variations: 1) Brown-butter pecan - brown the butter, add 100 g toasted pecans. 2) Chocolate swirl - marble in 100 g melted dark chocolate.

Tips: 1) Bananas black all over - starch turned to sugar, so flavour comes through. 2) Stop at the last streak of flour - overmixing toughens the crumb. 3) Bake low, tent with foil at 40 min, for an even rise, no dome."""

MAX_CHARS = 1000
MIN_CHARS = 1


def guard(text: str) -> None:
    """Fail loudly unless the text passes the sealed gate."""
    if not text.strip():
        raise ValueError("recipe is blank")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"recipe is {len(text)} characters, "
            f"must be {MIN_CHARS}-{MAX_CHARS}"
        )
    text.encode("utf-8")  # raises UnicodeEncodeError if not valid UTF-8


def main() -> int:
    try:
        guard(RECIPE)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    except UnicodeEncodeError as exc:
        print(f"error: recipe is not valid UTF-8: {exc}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(RECIPE)

    # Verify by reading the file back byte-for-byte.
    with open(out_path, "rb") as fh:
        raw = fh.read()
    if raw != RECIPE.encode("utf-8"):
        print("error: written file differs from recipe", file=sys.stderr)
        return 1
    check = raw.decode("utf-8")
    if len(check) != len(RECIPE) or not check.strip():
        print("error: verification read-back failed", file=sys.stderr)
        return 1

    print(f"wrote {out_path} ({len(RECIPE)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
