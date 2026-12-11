"""Write one short DIY recipe inspired by the public notes of Dior Sauvage.

The program emits a single text artifact: an original home-blend formula
built from the published note pyramid (Calabrian bergamot on top; Sichuan
pepper, lavender and star anise in the heart; ambroxan and vanilla at the
base). It is an inspired-by recipe for a home blender, not the commercial
formula, and it carries proportions, process, maceration, dilution and
safety notes inside the 1000-character gate.
"""

import os

RECIPE = """Sauvage-inspired DIY, 30 ml, ~15% EDP. Original home formula from the public notes, not the commercial one.
Concentrate 4.5 g: Calabrian bergamot FCF 1.35 g (top); Sichuan pepper CO2 0.40 g, lavender oil 0.90 g, star anise oil 0.15 g (heart); ambroxan crystals 1.35 g, vanilla absolute 0.35 g (base).
Method: dissolve ambroxan in 25.5 ml perfumer's alcohol (96% ethanol), bottle in a hand-hot water bath, swirling until clear. Add vanilla, lavender, pepper, anise, swirling between each; bergamot last. Cap, shake 30 seconds.
Macerate 14 days cool/dark, shaking daily week one, then rest. Coffee-filter into a 30 ml sprayer (4.5 g in 25.5 ml alcohol = ~15%). Bergamot flashes, peppered lavender follows, ambroxan-vanilla holds the dry-down.
Safety: patch-test inside elbow, wait 24 h. FCF bergamot avoids sun-sensitivity; still shield sprayed skin from strong sun. Ethanol is flammable: no flames/sparks, ventilate, gloves, keep from children/eyes. Store capped, cool, dark; use within 12 months."""


def main() -> None:
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry must be 1..1000 chars, got {len(text)}"
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
