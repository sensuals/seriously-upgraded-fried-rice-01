"""Write the seriously upgraded fried rice recipe to entry.txt."""

import os

RECIPE_LINES = [
    "PRAWN-HEAD OIL & TAMARIND FRIED RICE",
    "400g cold cooked jasmine rice. Protein: 160g prawns, heads saved (200g shells ok). Sauce: 2 tsp fish sauce, 2 tsp tamarind, 2 tsp palm sugar, 1 tsp soy. Veg: 70g peas, 50g chives, 3cm. Egg: 2 eggs (100g) beaten. Aromatics: shallot 25g, garlic 12g, chilli 1, scallion whites 30g.",
    "1) Med-high, 2 tbsp oil: heads 3 min, press till brick-red; strain, top up to 2 tbsp. 2) High, 1 tbsp prawn oil: egg 30 sec ribbons, out; prawns 90 sec, pink, out. 3) High, 1 tbsp oil: scallion whites char 30 sec, black-edged; shallot/garlic/chilli 30 sec pale gold. 4) High: rice press 30 sec, toss 90 sec. Sauce round hot edge, toss 30 sec till glossy, sweet-sour first, savoury last. Peas, prawns, egg, chives 30 sec; lime wedges.",
    "Variations: 1) Squid rings 120g, 45 sec. 2) No heads: shrimp paste 1 tsp, 20 sec, chicken 150g.",
    "Tips: 1) Separate: tray-dry 20 min, break lumps cold. 2) Smoky: head oil, charred scallion, pressed rice. 3) Never soggy: 25ml sauce late, serve now.",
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
