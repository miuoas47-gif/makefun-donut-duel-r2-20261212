#!/usr/bin/env python3
import os

ENTRY = """Brown Butter Miso Donuts with Yuzu Glaze
Yield: 12 rings. Twist: brown butter, white miso and yuzu — nutty, savoury, bright citrus in one bite.
Dough: 500g bread flour, 60g sugar, 7g instant yeast, 8g fine salt, 240ml warm milk (38C), 2 eggs, 80g butter, browned and cooled, 25g white miso.
Glaze: 200g icing sugar, 45ml yuzu juice, 1 tsp yuzu zest, 1 tsp toasted sesame seeds, pinch flaky salt.
1. Brown butter 4-5 min until amber and hazelnut-scented; cool 10 min. Whisk flour, sugar, yeast, salt. Add milk, eggs, miso, butter; knead 10 min until smooth, glossy and elastic.
2. Cover; rise 60-75 min at 24C until doubled. Roll 1.5cm thick, cut 8cm rings with 3cm holes, place on floured parchment; rest 30 min until puffy.
3. Fry in 175C neutral oil, 60-75 seconds per side, until deep golden with a pale equator. Drain 2 min on a rack.
4. Whisk glaze to thick ribbons. Dip warm donuts once, scatter sesame and flaky salt. Set 10 min; eat same day, still faintly warm."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY + "\n"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(ENTRY)

if __name__ == "__main__":
    main()
