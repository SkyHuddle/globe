"""Render the Real vinyl stickers the places cache lacks (300 pt art on 380 pt canvas at 3x) into this idea's scratch folder."""
import sys, os; sys.path.insert(0, '/home/user/v2/stickers9')
import skia, vinyl
D = '/home/user/v2/out/v5/country-stack/'; OLD = '/home/user/v2/out/v4/places/'
for c in sys.argv[1:] or vinyl.COUNTRIES:
    if os.path.exists(OLD + f'st_{c}.png') or os.path.exists(D + f'st_{c}.png'): continue
    s = skia.Surface(1140, 1140); k = s.getCanvas(); k.clear(0); k.scale(3, 3)
    vinyl.draw(k, c, 190, 190, 300); s.makeImageSnapshot().save(D + f'st_{c}.png', skia.kPNG); print(c, flush=True)
