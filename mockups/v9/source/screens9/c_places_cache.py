"""Render each Real vinyl sticker once, 300 pt wide art on a 380 pt transparent canvas at 3x, into the scratch folder."""
import sys, os; sys.path.insert(0,'/home/user/v2/stickers9')
import skia, vinyl
D='/home/user/v2/out/v4/places/'
for c in sys.argv[1:] or vinyl.COUNTRIES:
    p=D+f'st_{c}.png'
    if os.path.exists(p): continue
    s=skia.Surface(1140,1140); k=s.getCanvas(); k.clear(0); k.scale(3,3)
    vinyl.draw(k,c,190,190,300); s.makeImageSnapshot().save(p, skia.kPNG); print(c)
