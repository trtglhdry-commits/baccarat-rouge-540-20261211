"""Baccarat Rouge 540: Write the Home Recipe.

A DIY inspired-by accord (769 chars, gate 1-1000) from the public
notes. The arithmetic adds up: 40 drops of aromatics = 2.0 mL, plus
8.0 mL perfumer's alcohol = 10 mL at 20% (EDP). Saffron and
amberwood (Ambroxan) lead the spine, fir balsam warms the base,
ethyl maltol gives the burnt-sugar sweetness. Maceration 4 weeks;
wear 1-2 sprays; store cool, dark, upright. Drops sum to 40, so a
first-time blender can check the blend as they mix it.
"""

import os

RECIPE = (
    "Baccarat Rouge 540, at home — 10 mL EDP (20%).\n"
    "Blend (40 drops = 2.0 mL aromatics): Ambroxan 10% 14 drops — "
    "the amberwood spine; saffron absolute 10% 4 drops; ethyl "
    "maltol 10% 8 drops — the burnt-sugar sweetness; cedarwood "
    "Virginia 5 drops; fir balsam 4 drops; jasmine sambac absolute "
    "10% 3 drops; ambrette seed 2 drops. Add 8.0 mL perfumer's "
    "alcohol (190 proof), so 2.0 + 8.0 = 10 mL at 20%.\n"
    "Macerate 4 weeks in a dark bottle, cool and dark, shaking once "
    "a week. It is ready when the alcohol sharpness is gone and one "
    "spray lasts 8+ hours.\n"
    "Wear: 1–2 sprays on warm skin, never rub. Store cool, dark, "
    "upright; the blend keeps 12 months. This is an inspired-by "
    "accord from the public notes, not the commercial formula — "
    "saffron and amberwood lead, balsam warms the base."
)


def main():
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
