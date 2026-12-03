"""Write the seriously upgraded fried rice recipe to entry.txt."""

import os

RECIPE_LINES = [
    "DOUCHI PORK CRISP & CHARRED CABBAGE FRIED RICE",
    "For 2. 400g cold cooked jasmine rice. Protein: 180g pork belly, 1cm cubes. Egg: 2 eggs (100g)+1 yolk beaten. Sauce: 2 tsp light soy, 1 tsp each dark soy, black vinegar; 2 tsp sugar. Douchi 1.5 tbsp rinse-chop. Veg: 120g dry cabbage 2cm, 50g scallion greens 3cm. Aromatics: garlic 15g, ginger 10g grated, chilli 1.",
    "1) Med, dry pan: pork 6 min till crisp gold; out, keep 2 tbsp fat. 2) High, 1 tbsp fat: egg 30 sec ribbons, out; cabbage press 60 sec char-spotted, out. 3) High, 1 tbsp fat: douchi/garlic/ginger/chilli 30 sec dark, fragrant. 4) High: rice press 40 sec, toss 90 sec till grains jump. Sauce round edge 20 sec caramel smoke, toss 30 sec. Pork, cabbage, egg 40 sec; scallion.",
    "Variations: 1) Chicken thigh 180g 1cm, 4 min crisp. 2) Tofu 180g oil-fry 3 min, douchi same.",
    "Tips: 1) Separate: cold dry rice, break lumps, one pan layer. 2) Smoky: pork fat, charred cabbage, caramel sauce edge. 3) Never soggy: cabbage dry, 20ml sauce, serve now.",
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
