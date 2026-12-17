import os

# The Perfect Iced Matcha Latte in Grams (gate: 1-500 characters).
# Ratio notes: 4g matcha whisked in 50g water at 75°C is strong enough to
# survive 170g milk + 100g ice; 10g honey balances without masking.
RECIPE = """Iced Matcha Latte (1 glass)
4g ceremonial matcha, 50g water at 75°C, 10g honey, 170g cold milk, 100g ice.
Sift matcha into a bowl, add water, whisk in a fast W motion 20 seconds until frothy with no clumps. Stir in honey.
Fill glass with ice, pour in milk, then slowly pour matcha over the back of a spoon so it layers on top. Stir before drinking.
Tip: never use boiling water — 75°C keeps matcha sweet, not bitter; 4g:50g makes it strong enough to survive the ice."""

assert 1 <= len(RECIPE) <= 500

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(RECIPE)
