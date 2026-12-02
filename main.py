#!/usr/bin/env python3
"""Seriously Upgraded Fried Rice — make.fun bounty entry.

Writes the complete recipe to /output/entry.txt (UTF-8, 1-1000 chars).
Self-contained: no network, no secrets, no git history reads.
"""

import os

RECIPE = """SERIOUSLY UPGRADED FRIED RICE (serves 2)
Upgrade: garlic-chilli butter. Melt 2 tbsp butter, fry 4 sliced garlic cloves 2 min till gold; lift chips. Stir in 1 tbsp chilli crisp + 1 tsp sugar.
Sauce: 1 tbsp light soy, 1 tbsp kecap manis, 1 tsp dark soy, 1 tsp sesame oil, 1/2 tsp white pepper.
You need: 2 cups cold day-old rice, 150g chicken thigh, 2 eggs, 1 cup peas+carrot+spring onion, 3 minced garlic cloves, 1 tsp grated ginger.
1. Smoking wok, 1 tbsp oil; chicken 3 min till brown, aside.
2. Eggs, scramble 1 min, aside.
3. 1 tbsp oil; garlic+ginger 30 sec, veg 2 min.
4. Rice in, press flat, 3 min still, toss 2 min.
5. Sauce + garlic-chilli butter over rice, toss 2 min. Chicken+egg back, 1 min. Top: garlic chips, spring onion, lime.
Variations: (a) Prawn-pineapple: 150g prawns, add 1/2 cup pineapple. (b) Veggie: 150g mushrooms+tofu.
Tips: (1) Cold day-old rice stays separate. (2) Smoking wok, don't crowd: smoky wok hei. (3) Sauce round the wok edge, never on the rice: never soggy."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")
    print(f"Wrote /output/entry.txt ({len(RECIPE)} chars)")


if __name__ == "__main__":
    main()
