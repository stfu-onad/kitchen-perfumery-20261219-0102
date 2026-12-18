import os

TEXT = """Black Opium-inspired perfume, 30 g (about 30 ml)
Use cosmetic-grade, skin-safe materials. Weigh on a 0.1 g scale into a clean glass bottle:
25.0 g perfumer's alcohol (96% ethanol)
1.2 g vanilla absolute
0.9 g black coffee CO2 extract
0.6 g jasmine absolute
0.5 g orange blossom absolute
0.4 g pear fragrance oil
0.2 g pink pepper oil
0.5 g patchouli oil
0.7 g cedarwood oil
5.0 g scent in 25.0 g alcohol: strong eau de parfum. Vanilla-coffee leads, jasmine/orange blossom is the heart, pear/pink pepper tops it, patchouli/cedar grounds it.
Steps: 1) Stir vanilla and coffee loose. 2) Add patchouli, cedar, jasmine, orange blossom, pear, pink pepper. 3) Add alcohol, cap, shake 1 minute. 4) Label the date; macerate cool and dark 14 days, shaking daily week one. 5) Paper-filter if cloudy; cure 7 more days, then spray.
Safety: flammable; keep from flames and eyes. Patch-test one spray inside the elbow, wait 24 hours; do not use if it itches or reddens. Avoid broken skin."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
