import os

RECIPE_TEXT = """Black Opium-Inspired Eau de Parfum (10 g batch)
Concentrate:
- Coffee absolute 0.35 g
- Vanillin (or vanilla absolute) 0.50 g
- Jasmine absolute 0.12 g
- Orange blossom absolute 0.10 g
- Pear accord (10% hexenyl acetate in ethanol) 0.23 g
- Pink pepper essential oil 0.15 g
- Patchouli essential oil 0.20 g
- Virginia cedarwood essential oil 0.25 g
Base: 96% perfumer's ethanol 8.10 g
Mix: Weigh concentrates into a clean glass vial; swirl 2 min until vanillin dissolves. Add ethanol, cap, shake 3 min. Rest dark at cool room temperature 3 weeks, shaking daily the first week. Chill 24 h, filter through a coffee filter into a spray bottle. Macerate 2 more weeks before use.
Patch test: dab 1 drop on inner forearm; wait 24 h. Stop if redness or itching. Keep away from eyes and flames; not for children or pregnant women; use within 12 months. Label: inspired by Black Opium, not affiliated."""

if len(RECIPE_TEXT) != 892:
    raise ValueError(f"Recipe must be exactly 892 characters, got {len(RECIPE_TEXT)}")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as entry_file:
    entry_file.write(RECIPE_TEXT)
