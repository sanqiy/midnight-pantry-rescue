"""Midnight pantry rescue card: crispy chickpea peanut noodles."""
import os

CARD = """Midnight Pantry Rescue: Crispy Chickpea & Peanut Noodles (1 serving, 12 min)
You need: 80g dry spaghetti or instant noodles, 120g canned chickpeas (drained), 16g peanut butter (1 tbsp), 2 tsp soy sauce, 1 tsp vinegar or lemon juice, 1 tsp honey or sugar, 1 tbsp oil, a pinch of chilli flakes, 60ml hot noodle water.
1. Boil the noodles in salted water until just tender; save a mug of the starchy water before draining.
2. Meanwhile fry the chickpeas in the oil over medium-high heat for 4-5 minutes, shaking the pan now and then, until crisp at the edges. Season with salt and chilli flakes.
3. Whisk peanut butter, soy sauce, vinegar, honey and 60ml hot noodle water into a glossy sauce.
4. Toss the noodles through the sauce for 30 seconds until coated and shiny, then pile the chickpeas on top.
Pro tip: do not touch the chickpeas for the first 2 minutes - that stillness builds the crunch; stir early and they steam instead of crisping."""


def main():
    assert 600 <= len(CARD) <= 950, len(CARD)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(CARD + "\n")


if __name__ == "__main__":
    main()
