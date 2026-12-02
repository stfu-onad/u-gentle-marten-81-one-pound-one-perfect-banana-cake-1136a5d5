"""One Pound, One Perfect Banana Cake — entry for make.fun bounty
u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5.

Writes one complete classic banana cake recipe (<= 1000 characters)
to /output/entry.txt: one pound each of flour, butter, sugar, eggs and
very ripe bananas, every amount repeated in grams, mixing and baking
steps with times and temperatures, two variation ideas and three
fail-proof tips (moist crumb, even rise, banana flavour that comes
through).
"""

import os

TEXT = (
    "One-Pound Banana Cake: flour 1 lb (454 g), softened butter 1 lb "
    "(454 g), caster sugar 1 lb (454 g), eggs 1 lb (454 g, about 8), "
    "mashed very ripe bananas 1 lb (454 g). Beat butter and sugar "
    "until pale, 3 min; beat in eggs one at a time, then stir in "
    "bananas. Fold in flour gently. Spoon into a greased 23 cm loaf "
    "tin; bake at 180\u00b0C (350\u00b0F) for 55-60 min until a skewer "
    "comes out clean. Cool 10 min in the tin, then on a rack. "
    "Variations: stir in 100 g dark chocolate chips, or swap half the "
    "sugar for brown sugar with a teaspoon of cinnamon. Tips: use "
    "black-spotted bananas for the strongest flavour; never overmix "
    "once the flour is in, or the crumb turns tough; test with a "
    "skewer, not the clock, for an even rise."
)


def main() -> None:
    # Self-check the gate the sealed scorer enforces: 1-1000 chars.
    text = TEXT.strip()
    assert 1 <= len(text) <= 1000, f"text is {len(text)} chars"
    assert text.count("454 g") == 5, "each of the five amounts in grams"

    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
