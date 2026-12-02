#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl — make.fun entry.

Writes the recipe text to /output/entry.txt, where the competition
harness reads it and applies the gate (UTF-8 text, 1-1000 characters).
The recipe upgrades a single pack of chicken instant noodles into a
coconut-curry prawn ramen.

The text is assembled from one constant per recipe section, in serving
order, so a single step can be revised without touching the others.
TEXT joins the sections with newlines — exactly the bytes the harness
reads.
"""

from pathlib import Path

# Title line: the dish, and the one pack it starts from.
TITLE = "Coconut-Curry Prawn Ramen — 1 pack chicken instant noodles."

# Broth first: bloom the curry paste, then build the coconut base.
BOOST = "BOOST: fry 1 tsp red curry paste in 1 tsp oil, medium heat, 30 sec, till nutty-smelling. Add 300 ml water, 200 ml coconut milk, half the seasoning sachet, 1 tsp fish sauce, 1 tsp sugar; simmer low 3 min, till it coats a spoon."

# Prawns poach in the broth but come out before anything else goes in.
PROTEIN = "PROTEIN: poach 6 prawns (80 g) 2 min till just pink; lift out."

# Sturdy stalks first; delicate leaves and sprouts at the very end.
VEG = "VEG: 60 g bok choy stalks 1 min; leaves + 40 g bean sprouts 30 sec."

# Noodles cook apart so they stay springy and the broth stays clean.
NOODLES = "NOODLES: boil apart in plain water 2 min only; drain; warm in broth at a bare simmer 30 sec."

# A jammy egg, halved over the top.
EGG = "EGG: 1 egg boiled 6.5 min, cooled, halved — jammy gold yolk."

# Finished off the heat so the lime stays bright.
TOPPINGS = "TOPPINGS: prawns, 1 tbsp crispy shallots, 1 tsp chilli oil, coriander, juice of 1/2 lime off the heat."

# Two swaps that keep the same one-pack base.
VARIATIONS = "VARIATIONS: 1) Chicken: 80 g thin slices instead of prawns, poach 4 min. 2) Satay: skip coconut milk; 500 ml water + 1 tbsp peanut butter whisked in."

# The three failure modes this recipe is built to avoid.
TIPS = "TIPS: 1) Noodles apart and slightly under stay springy, never soggy. 2) Coconut milk must never boil hard; it splits. 3) Lime off the heat — boiled lime turns bitter."

# Serving order: title first, then the sections as they happen at the stove.
SECTIONS = (TITLE, BOOST, PROTEIN, VEG, NOODLES, EGG, TOPPINGS, VARIATIONS, TIPS)
TEXT = "\n".join(SECTIONS)


def write_entry(path: str = "/output/entry.txt") -> Path:
    out = Path(path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")
    return out


if __name__ == "__main__":
    write_entry()
