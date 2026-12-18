import os

RECIPE = """Kitchen perfume inspired by Black Opium, 30 g total
Pick cosmetic-grade materials meant for skin use.
On a 0.1 g kitchen scale, weigh into a glass bottle:
vanilla absolute 1.2 g; black coffee CO2 extract 0.9 g;
jasmine absolute 0.6 g; orange blossom absolute 0.5 g;
pear fragrance oil 0.4 g; pink pepper oil 0.2 g;
patchouli oil 0.5 g; cedarwood oil 0.7 g.
Scent adds to 5.0 g; add 25.0 g perfumer's alcohol (96%).
Stir the thick absolutes loose first, add the oils,
then the alcohol. Cap it and shake for a full minute.
Vanilla and coffee lead; white flowers form the heart;
pear and pink pepper sparkle on top; patchouli and
cedar hold the base. Label it with today's date.
Macerate somewhere cool and dark for 14 days, shaking
daily through week one. Filter if cloudy, cure 7 more
days, then decant into a spray bottle.
Patch test one spray inside your elbow and wait 24 h;
skip it if skin itches or reddens. Flammable: keep
away from flames, eyes, broken skin and children."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(RECIPE)
