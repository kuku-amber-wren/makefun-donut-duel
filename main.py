"""Entry for Donut Duel: Recipes Go Head to Head.

A complete glazed yeast donut recipe a beginner can cook from:
exact amounts, a timed method, and a vanilla glaze, for a dozen
donuts. The program validates a 1000-character gate and writes
the recipe to /output/entry.txt.
"""

import os


MAX_CHARS = 1000

ENTRY = (
    "Classic Glazed Yeast Donuts (makes 12). Ingredients: 2 1/4 "
    "tsp active dry yeast, 3/4 cup warm milk (110F), 1/4 cup "
    "sugar, 2 1/2 cups flour, 1/2 tsp salt, 1/4 tsp nutmeg, 1 "
    "egg, 2 tbsp softened butter, oil for frying. Glaze: 1 cup "
    "powdered sugar, 2 tbsp milk, 1/2 tsp vanilla. Method: "
    "Dissolve yeast in warm milk with 1 tsp sugar; rest 10 min "
    "until foamy. Mix in remaining sugar, flour, salt, nutmeg, "
    "egg, and butter; knead 8 min until smooth. Rise 1 hour until "
    "doubled. Roll to 1/2 inch, cut 12 rings, rise 30 min. Fry "
    "at 350F, 1 min per side, until golden; drain on paper "
    "towels. Whisk glaze; dip warm donuts, cool 10 min to set. "
    "Serve warm."
)


def build_entry() -> str:
    """Return the donut recipe.

    Revised draft: added the yield (12), a pinch of nutmeg for
    flavour, draining on paper towels, and serving warm, so a
    beginner has no gaps to guess through.
    """
    return ENTRY


def check_entry(entry: str) -> None:
    """Enforce the gate: text within 1000 chars, and complete."""
    assert 0 < len(entry) <= MAX_CHARS, f"entry is {len(entry)} characters"
    assert entry.strip(), "entry must not be blank"
    for part in ("Ingredients:", "Glaze:", "Method:"):
        assert part in entry, f"entry is missing {part}"


def main() -> None:
    entry = build_entry().strip()
    check_entry(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"OK: {len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()
