"""Write the seriously upgraded fried rice recipe to entry.txt."""

import os

RECIPE_LINES = [
    "CURRY-LEAF TAMARIND FRIED RICE",
    "400g cold cooked rice. Sauce: 2 tbsp tamarind, 1 tbsp soy, 2 tsp fish sauce, 1 tsp sugar, 1/2 tsp salt. 3 eggs (150g), 150g chicken thigh cubes, 60g peas, 60g carrot. Aromatics: 20 curry leaves, 1 tsp mustard seed, 2 chillies, 60g shallot, 20g garlic, 1 tsp turmeric.",
    "Coconut oil 2 tbsp, high 1 min: mustard seed pops 20 sec, leaves + chillies crisp 20 sec, out. Chicken high 3 min, edges brown. Shallot + garlic 1 min golden, peas + carrot 1 min. Push aside, eggs scramble 30 sec, ribbons.",
    "Rice in, break lumps, high 3 min, press 30 sec to crisp. Sauce round hot pan edge, toss 1 min glossy, turmeric through. Off heat: 1 tbsp lime, leaves back, 30g cashews. Smoky, sour-savoury, crunchy.",
    "Variations: 1) 150g prawns swap chicken, 90 sec only. 2) 150g mushrooms browned 4 min, +1 tsp soy.",
    "Tips: 1) Separate: cold dry rice, spread 10 min uncovered. 2) Smoky: sauce on bare hot metal, rice pressed 30 sec. 3) Never soggy: dry veg, sauce last, serve now, no lid.",
]

ENTRY = "\n".join(RECIPE_LINES)

# The harness runs this program twice and compares the bytes, so the
# recipe above is a fixed constant: no clock, no randomness, no input.
OUTPUT_NAME = "entry.txt"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, OUTPUT_NAME)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
