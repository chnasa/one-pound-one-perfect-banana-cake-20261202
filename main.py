# Banana Pound Cake — 1 lb each of flour, butter, sugar, eggs, bananas
"""One Pound, One Perfect Banana Cake — entry writer.

Writes the exact recipe text to <MAKEFUN_OUTPUT_DIR>/entry.txt
(default /output). Deterministic: fixed string, no network, no clock,
no randomness, no file reads.
"""

# Verified: entry.txt is 988 chars (SHA256 68078e2e...ffe8df8), gate 1-1000.
import os

RECIPE = (
    "BANANA POUND CAKE\n"
    "1 lb (454g) plain flour, 1 lb (454g) butter, 1 lb (454g) sugar, 1 lb (454g) eggs (9 large), 1 lb (454g) very ripe bananas, peeled, 2 tsp baking powder, 1 tsp salt, 2 tsp vanilla.\n"
    "1. Heat oven to 175C (350F). Grease and flour two 9x5-in loaf pans.\n"
    "2. Mash bananas, leave some chunks.\n"
    "3. Beat butter and sugar 5 min until pale and fluffy. Add eggs one at a time, then bananas and vanilla.\n"
    "4. Fold in flour, baking powder and salt in two parts, just until combined.\n"
    "5. Divide between pans. Bake 60-70 min until a skewer comes out clean, tops spring back, deep gold and smelling of caramelised banana.\n"
    "6. Cool 15 min in pans, turn out onto a rack.\n"
    "Variations: Choc-banana: fold in 100g dark choc chips, 2 tbsp cocoa. Walnut: add 100g toasted walnuts, 1 tsp cinnamon.\n"
    "Tips: 1) Bananas with skins nearly black; yellow ones bake bland. 2) Cream the full 5 min, don't open the oven before 30 min, or the rise sinks. 3) Stop folding once flour disappears, or the crumb turns dry."
)


def main() -> None:
    if not 1 <= len(RECIPE) <= 1000 or not RECIPE.strip():
        raise ValueError("recipe must be 1-1000 non-blank characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
