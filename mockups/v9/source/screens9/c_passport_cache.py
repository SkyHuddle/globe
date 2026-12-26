"""Render each vinyl sticker once, 560 px wide area, to RGBA cache."""
import sys; sys.path.insert(0,'/home/user/v2/stickers9')
import vinyl, skia, os
from concurrent.futures import ProcessPoolExecutor
OUT='/home/user/v2/out/v4/passport/st_%s.png'
def one(c, S=300, k=3):                       # sticker 200 pt wide in a 300 pt square at 3x
    f=OUT%c
    if os.path.exists(f): return f
    s=skia.Surface(S*k,S*k); cv=s.getCanvas(); cv.clear(0); cv.scale(k,k); vinyl.draw(cv,c,S/2,S/2,200)
    s.makeImageSnapshot().save(f, skia.kPNG); return f
if __name__=='__main__':
    with ProcessPoolExecutor(4) as p: print(list(p.map(one, vinyl.COUNTRIES)))
