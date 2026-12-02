"""Write the seriously upgraded fried rice recipe to entry.txt."""

import os

RECIPE_LINES = [
    "CURRY-LEAF TAMARIND FRIED RICE",
    "400g cold cooked rice (2 servings). Sauce: 2 tbsp tamarind paste, 1 tbsp light soy, 2 tsp fish sauce, 1 tsp sugar, 1/2 tsp salt. 3 eggs (150g) beaten, 150g chicken thigh in 1cm cubes, 60g peas, 60g carrot dice. Aromatics: 20 curry leaves, 1 tsp mustard seeds, 2 dried chillies, 60g shallots sliced, 20g garlic minced, 1 tsp turmeric, 2 tbsp coconut oil.",
    "High heat, oil 1 min: mustard seeds pop 20 sec, curry leaves + chillies crisp 20 sec, lift leaves out. Chicken high 3 min till edges brown. Shallot + garlic 1 min golden, peas + carrot 1 min. Push aside, eggs in, scramble 30 sec into soft ribbons.",
    "Rice in, break every lump: high 3 min tossing, press flat 30 sec for crisp grains. Sauce round the bare hot pan edge, toss 1 min till glossy, turmeric through. Off heat: 1 tbsp lime juice, leaves back, 30g toasted cashews. Smoky, sour-savoury, crunchy, grains separate.",
    "Variations: 1) Prawn: 150g prawns instead of chicken, 90 sec only. 2) Mushroom: 150g mushrooms browned 4 min, add 1 tsp soy.",
    "Tips: 1) Separate: cold dry rice spread 10 min, never cover it hot. 2) Smoky: sauce on bare hot metal, rice pressed 30 sec undisturbed. 3) Never soggy: dry veg, sauce last, serve at once, no lid.",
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
