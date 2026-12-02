#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe.

Writes the recipe to /output/entry.txt (or a path given on the
command line). Python 3 standard library only.
"""

import sys
from pathlib import Path

# One entry per line, in serving order.
LINES = (
    "SERIOUSLY UPGRADED FRIED RICE (serves 2)",
    "Upgrade: garlic-chilli butter. Melt 2 tbsp butter, fry 4 sliced "
    "garlic cloves 2 min till gold; lift chips. Stir in 1 tbsp chilli "
    "crisp + 1 tsp sugar.",
    "Sauce: 1 tbsp light soy, 1 tbsp kecap manis, 1 tsp dark soy, "
    "1 tsp sesame oil, 1/2 tsp white pepper.",
    "You need: 2 cups cold day-old rice, 150g chicken thigh, 2 eggs, "
    "1 cup peas+carrot+spring onion, 3 minced garlic cloves, "
    "1 tsp grated ginger.",
    "1. Smoking wok, 1 tbsp oil; chicken 3 min till brown, aside.",
    "2. Eggs, scramble 1 min, aside.",
    "3. 1 tbsp oil; garlic+ginger 30 sec, veg 2 min.",
    "4. Rice in, press flat, 3 min still, toss 2 min.",
    "5. Sauce + garlic-chilli butter over rice, toss 2 min. "
    "Chicken+egg back, 1 min. Top: garlic chips, spring onion, lime.",
    "Variations: (a) Prawn-pineapple: 150g prawns, add 1/2 cup "
    "pineapple. (b) Veggie: 150g mushrooms+tofu.",
    "Tips: (1) Cold day-old rice stays separate. (2) Smoking wok, "
    "don't crowd: smoky wok hei. (3) Sauce round the wok edge, "
    "never on the rice: never soggy.",
)


REQUIRED_SECTIONS = ("SERIOUSLY UPGRADED FRIED RICE", "Upgrade:",
                      "Sauce:", "You need:", "Variations:", "Tips:")


def build_recipe() -> str:
    """Assemble the recipe text, ending with a trailing newline."""
    text = "\n".join(LINES) + "\n"
    missing = [s for s in REQUIRED_SECTIONS if s not in text]
    if missing:
        raise ValueError(f"recipe is missing sections: {missing}")
    if len(text) - 1 != 994:
        raise ValueError(f"recipe should be 994 chars, got {len(text) - 1}")
    return text


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    out_path = Path(argv[0]) if argv else Path("/output/entry.txt")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(build_recipe(), encoding="utf-8")
    print(f"Wrote {len(build_recipe()) - 1} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
