"""Deterministic entry writer: one short iced matcha latte recipe in grams."""

import os

LINES = [
    "Perfect Iced Matcha Latte (350g)",
    "4g ceremonial matcha, 40g hot water, 180g cold milk, 12g honey, 110g ice.",
    "1. Sift matcha into a bowl; add water at 75-80C, never boiling - it turns bitter.",
    "2. Whisk fast in a W motion 20 seconds, until frothy, no clumps.",
    "3. Stir honey and 0.3g salt into warm matcha to dissolve.",
    "4. Ice in glass, pour milk, float matcha slowly over a spoon's back for clean layers. Stir, sip.",
    "Tip: matcha:water 1:10; past 1:8 it turns grassy, weaker vanishes in milk.",
]


def build_entry():
    """Join the recipe lines, enforcing the kit's 500-character cap."""
    entry = "\n".join(LINES) + "\n"
    assert len(entry.rstrip("\n")) <= 500, "entry exceeds 500 characters"
    return entry


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(build_entry())


if __name__ == "__main__":
    main()
