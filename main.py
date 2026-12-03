import os

# 945 chars: exact amounts, timed steps, 2 variations, 3 tips.
TEXT = """Golden Cloud Omelette (1 pan, 6 min)
3 eggs, 1 tbsp milk, 1/4 tsp salt, 2 grinds pepper, 1 tsp butter, 30g grated cheddar, 1 tbsp chopped chives, 1/2 tsp lemon zest.
1) Whisk eggs, milk, salt, pepper 30 sec until yolks vanish.
2) Nonstick pan, medium-low heat 1 min; melt butter until foaming, not brown.
3) Pour eggs in. Stir slowly with a spatula in small circles 60-90 sec, pulling edges to centre, until soft curds form and top is still glossy-wet.
4) Off heat. Scatter cheddar, chives, zest. Lid on 30 sec to melt.
5) Fold in thirds, slide onto a warm plate. Rest 30 sec: centre stays custardy, outside golden.
Variations: (a) Kimchi-cheese: swap chives/zest for 2 tbsp chopped kimchi + 1 tsp sesame oil. (b) Miso-mushroom: fry 60g sliced mushrooms 2 min first, whisk 1 tsp miso into eggs.
Tips: 1) Medium-low only — high heat makes rubber. 2) Pull it wet; carryover heat finishes it. 3) Salt in the whisk, never on top, for even seasoning."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
