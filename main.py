#!/usr/bin/env python3
"""One Pan, One Perfect Omelette.

Writes a single complete omelette recipe as plain text to
/output/entry.txt. Standard library only, Python 3.13.

The recipe is a fixed text: exact amounts for the eggs, the
fillings and the extras, step-by-step cooking with times and
heat, two variation ideas, and three tips for an omelette that
stays fluffy and golden and never turns rubbery. The gate
requires 1 to 1000 characters of UTF-8 text.
"""

import os

RECIPE = """ONE PAN, ONE PERFECT OMELETTE (serves 1)

YOU NEED
3 large eggs, 1 tbsp cold water, 1/4 tsp salt, pinch of pepper, 1 tbsp butter, 2 tbsp grated Gruyere, 1 tbsp chives, 1 tbsp diced tomato.

COOK
1. Whisk eggs, water, salt, pepper 30 seconds until frothy.
2. Melt butter in an 8-inch pan over medium heat, 1 min, until foaming.
3. Pour in eggs; stir 20 sec, scraping edges in, until soft curds form.
4. Stop stirring; tilt to spread. Cook 30 sec on medium-low until just set, still glossy.
5. Top one half with cheese, chives, tomato; fold over onto a plate. Rest 30 sec.

VARIATIONS
- Smoky mushroom: saute 3 sliced mushrooms in the butter 2 min; add smoked paprika.
- Green goddess: whisk 1 tbsp pesto into eggs; fill with spinach, feta, lemon zest.

FLUFFY & GOLDEN: 3 TIPS
1. Water, not milk: it steams and lifts the eggs.
2. Pull off heat while glossy; carryover heat finishes it. Overcooking makes rubber.
3. Keep heat medium or below; never brown the butter. Gold comes from gentle heat.
"""


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Clean only files inside the output directory; never remove
    # the directory itself (the grader may run with a root-owned
    # output dir inside a sticky parent, where rmdir fails EPERM).
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path) or os.path.islink(path):
            try:
                os.remove(path)
            except OSError:
                pass  # best effort: a foreign-owned leftover must not fail the run
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars, gate is 1-1000"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
