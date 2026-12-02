"""Golden Miso Brown-Butter Fried Rice — make.fun one-liner entry.

Writes one complete fried-rice recipe (<=1000 chars) to the entry file.
Output resolution, in order: $ENTRY_OUT (file or directory),
$MAKEFUN_OUTPUT_DIR, /output/entry.txt, then ./entry.txt as last resort.
Pure standard library; reads nothing outside this repository.
"""

import os
import sys


RECIPE_TITLE = "GOLDEN MISO BROWN-BUTTER FRIED RICE (serves 2)"


def ingredients_block():
    """Exact amounts for rice, sauce, protein, veg, egg and aromatics."""
    return "\n".join(
        [
            "Rice: 3 cups day-old jasmine, fridge-cold.",
            "Sauce: 1 tbsp white miso, 1 tbsp kecap manis, 1 tsp soy, 1 tsp rice vinegar, 1/2 tsp sesame oil.",
            "Protein: 2 lap cheong, sliced thin; 8 shrimp, peeled.",
            "Veg: 1/2 cup peas, 1/2 cup corn, 2 scallions, sliced.",
            "Egg: 2, beaten, salted. Aromatics: 3 garlic cloves, 1 tbsp ginger, 1 chilli.",
        ]
    )


def method_block():
    """Step-by-step cooking with times and heat levels."""
    return "\n".join(
        [
            "1. Wok on high, 1 tbsp oil; sear sausage and shrimp 2 min; remove.",
            "2. Melt 2 tbsp butter till nutty brown, 1 min; garlic, ginger, chilli 30 sec.",
            "3. Scramble eggs 45 sec into soft curds; remove.",
            "4. High heat, rice in, press flat 1 min to crisp the base, toss 2 min.",
            "5. Sauce over, toss 1 min; fold in protein, veg, egg; scallions last, 30 sec.",
        ]
    )


def extras_block():
    """Two variation ideas plus three tips for separate, smoky, never-soggy grains."""
    return "\n".join(
        [
            "Variations: crispy tofu and mushrooms instead of sausage; gochujang and kimchi instead of miso.",
            "Tips: cold day-old rice only; never crowd the wok, cook in two batches; let the rice sit still to catch wok hei; no extra soy at the end, it steams soggy.",
        ]
    )


def assemble_recipe():
    """Assemble the single entry text from its three sections."""
    return "\n".join(
        [RECIPE_TITLE, ingredients_block(), method_block(), extras_block()]
    )


def resolve_output_path():
    """Pick where entry.txt goes, following the grader's environment."""
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return os.path.join(output_dir, "entry.txt")
    return "/output/entry.txt"


def write_entry(path, text):
    """Write the entry text as UTF-8, creating parent dirs if needed."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def main():
    text = assemble_recipe()
    if not (1 <= len(text) <= 1000):
        print(f"entry is {len(text)} chars, must be 1-1000", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    try:
        target = resolve_output_path()
    except Exception:
        target = os.path.join(os.getcwd(), "entry.txt")
    try:
        write_entry(target, text)
    except OSError:
        target = os.path.join(os.getcwd(), "entry.txt")
        write_entry(target, text)
    print(f"wrote {len(text)} chars to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
