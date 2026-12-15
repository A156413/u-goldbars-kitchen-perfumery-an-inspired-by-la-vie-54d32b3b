"""Kitchen perfumery: an original inspired-by La Vie Est Belle recipe.

Built only from the public note pyramid. The scent oils total 6.00 g and
the alcohol 24.00 g, so a beginner weighs a round 30.00 g batch (20%
fragrance) on a 0.01 g kitchen scale.
"""

TITLE = "La Vie Est Belle, inspired-by (original blend, 30g spray)"

# (layer, note, grams) -- top, heart, then base, as publicly listed.
NOTES = [
    ("Top", "blackcurrant", 0.40),
    ("Top", "pear", 0.50),
    ("Heart", "iris", 0.60),
    ("Heart", "jasmine", 0.70),
    ("Heart", "orange blossom", 0.50),
    ("Base", "praline", 1.00),
    ("Base", "vanilla", 0.90),
    ("Base", "patchouli", 0.50),
    ("Base", "tonka bean", 0.90),
]
ALCOHOL_G = 24.00


def ingredient_line():
    layers = []
    for layer in ("Top", "Heart", "Base"):
        items = ", ".join(
            f"{note} {grams:.2f}g" for name, note, grams in NOTES if name == layer
        )
        layers.append(f"{layer}: {items}")
    scent = sum(grams for _, _, grams in NOTES)
    return (
        "Weigh oils/accords. " + ". ".join(layers)
        + f". Plus perfumer's alcohol {ALCOHOL_G:.2f}g. "
        + f"Total {scent + ALCOHOL_G:.2f}g (scent {scent:.2f}g)."
    )


STEPS = [
    "1) Tare a clean glass spray bottle on a 0.01g scale. Add base, "
    "then heart, then top, swirling 30 seconds per layer.",
    "2) Add alcohol slowly, cap, shake gently 1 minute until clear.",
    "3) Macerate capped, dark and cool, 14 days: shake daily in week "
    "1, then leave alone. Rest 2 days, test on paper: juicy fruit, "
    "powdery florals, then warm praline-vanilla-tonka over patchouli.",
]
SAFETY = (
    "Patch test first: dab a little on your inner elbow, wait 24 hours, "
    "and do not wear it if redness or itching appears."
)


def recipe():
    return "\n".join([TITLE, ingredient_line(), *STEPS, SAFETY]) + "\n"


def main():
    import os

    text = recipe()
    assert 1 <= len(text) <= 800, len(text)
    assert abs(sum(g for _, _, g in NOTES) - 6.00) < 1e-9
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
