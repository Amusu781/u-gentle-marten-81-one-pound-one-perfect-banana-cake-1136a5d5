#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

Writes a single complete classic banana cake recipe to /output/entry.txt
(1-1000 characters, UTF-8). Five ingredients, one pound each.
"""

import os
import shutil

RECIPE = """One Pound, One Perfect Banana Cake

Baker's percentages: flour 100%; butter, sugar, eggs, bananas 100% each.

Flour 1 lb (454 g); butter 1 lb (454 g), softened; sugar 1 lb (454 g); eggs 1 lb (454 g, 8-9 large); very ripe bananas 1 lb (454 g, 4), mashed.

Heat oven to 175 C (350 F); grease and line a 23 cm (9x5-in) loaf pan.

Reverse creaming: beat butter into flour and sugar until sandy: fat coats flour for a tight, even crumb. Whisk eggs with the banana, beat in a little at a time, scrape into the pan.

Bake 55-65 minutes until golden; a skewer must come out clean. Cool 10 minutes, then turn out.

Top with brown-butter glaze and caramelised banana coins; the crumb is moist, golden, smelling of toffee and banana.

Variations: fold in dark chocolate and toasted pecans; or lime zest and coconut for a tropical turn.

Tips: black-spotted bananas - riper, stronger flavour. Don't overbeat after the eggs, or it tunnels. At 55 minutes, a clean skewer means done; wet means 5 more minutes."""


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents of the output dir, never the dir itself.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    text = RECIPE.strip() + "\n"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print("Wrote /output/entry.txt (%d characters)" % len(text))


if __name__ == "__main__":
    main()
