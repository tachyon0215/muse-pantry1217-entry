"""Write the selected midnight pantry recipe card (see SELECTION.md).

Candidate A, peanut-chili pantry noodles, scored highest against the
judge brief: hot, one pot, entirely long-keeping cupboard staples,
exact sauce ratios, and a pro tip aimed at the dish's one failure mode
(a sauce that seizes into paste).
"""

import os

TEXT = """Midnight Peanut-Chili Noodles — 1 bowl, 12 minutes, one pot
Salty, sweet, sour, hot: a glossy sauce from jars you already own.
Need: 100 g spaghetti (or any noodles); 2 Tbsp peanut butter;
1 Tbsp soy sauce; 2 tsp each rice vinegar and sugar;
1 tsp chili crisp (or flakes + 1 tsp oil); 1/2 tsp garlic powder.
1. Boil noodles in water with 1 tsp salt, stopping 1 minute shy of
the packet time. Save 120 ml hot noodle water, then drain.
2. Meanwhile whisk everything else in your eating bowl, then whisk
in 3 Tbsp hot noodle water until glossy and pourable.
3. Add noodles; toss 30 seconds off the heat until coated.
Too thick? Add noodle water 1 Tbsp at a time.
Pro tip: the sauce should look too thin before the noodles land —
starch and cooling thicken it as you toss. If it seizes, loosen
with water 1 tsp at a time, never more peanut butter.
Swaps: tahini for peanut butter, same ratio; 80 g frozen peas
can join the pot for the last minute."""

# Gate: UTF-8 text of 1 to 1000 characters; brief asks for 600-950.
assert 600 <= len(TEXT) <= 950, len(TEXT)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
