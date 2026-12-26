"""The plain sticker: any country without a drawing yet. One recipe for all of them, from border data alone:
a round of the map's sea, the country on it in its continent's colour, the name in the set's chunky letters, cut and laminated by style_b's own vinyl code.
    plain(key) -> path of a 900 px picture, the same format as the drawn stickers' cache (sticker 600 wide, centred)"""
import sys, os, math; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
import numpy as np, skia
from scipy import ndimage as ndi
from passport.util import world, _area
import style_b as B
from style_b import INK, CREAM, W, circ, union, line, fill, shape, spline
from vinyl_europe_central import lettering
DIR = '/home/user/v2/out/v9/stickers/9/'; VERSION = 10
SEA, SEA_D, LINE = 0x2468C8, 0x1B4FA3, 0x5C97E6
TONE = dict(OC=(0xFF7AB8, 0xE8559C, 0xFFB3D7), EU=(0xFFC53D, 0xF3A021, 0xFFE08F))
# key: world id, continent, words, tilt, extra turn of nothing else. The box the shape is fitted into is the same for all.
PLAIN = dict(new_zealand=('554', 'OC', ('NEW', 'ZEALAND'), 1.5), ireland=('372', 'EU', ('IRELAND',), -1.5))

def rings(i, small=.004):
    """Main land and near islands, projected flat, y down."""
    P = sorted((p[0] for p in world()[i]), key=lambda r: -_area(r)); m = P[0]; mid = m.mean(0); q = math.cos(math.radians(mid[1]))
    keep = [r for r in P if _area(r) >= small * _area(m) and np.hypot(*(r.mean(0) - mid)) < 14]
    return [np.c_[(r[:, 0] - mid[0]) * q, -(r[:, 1] - mid[1])] for r in keep]

def soft(r, step=.55, sig=3.0):
    """A coastline drawn with a thick pen: evenly spaced points, small bays rounded away."""
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(np.r_[r, r[:1]], axis=0).T))]; n = max(14, int(d[-1] / step)); u = np.linspace(0, d[-1], n, endpoint=False); a = np.r_[r, r[:1]]
    x, y = (ndi.gaussian_filter1d(np.interp(u, d, a[:, j]), sig, mode='wrap') for j in (0, 1)); p = skia.Path(); p.addPoly([skia.Point(float(i), float(j)) for i, j in zip(x, y)], True); return p

def land(i, x0, y0, x1, y1, fatten=3.2):
    R = rings(i); a = np.concatenate(R); lo, hi = a.min(0), a.max(0); k = min((x1 - x0) / (hi[0] - lo[0]), (y1 - y0) / (hi[1] - lo[1])); o = np.array([(x0 + x1) / 2, (y0 + y1) / 2]) - (lo + hi) / 2 * k
    p = union(*[soft(r * k + o, sig=3.0 if len(r) > 60 else 1.2) for r in R]) if len(R) > 1 else soft(R[0] * k + o)
    fat = skia.Path(); skia.Paint(Style=skia.Paint.kStroke_Style, StrokeWidth=fatten, StrokeJoin=skia.Paint.kRound_Join).getFillPath(p, fat, None, 16); return union(skia.Simplify(p), skia.Simplify(fat))      # narrow necks and thin islands keep their colour inside the ink

def art(key):
    i, cont, names, _ = PLAIN[key]; col, dk, lt = TONE[cont]; two = len(names) > 1
    def draw(c):
        cx, cy, r = 56, 48 if two else 55, 42; disc = circ(cx, cy, r)
        grid = []
        for f in (.36, .74):
            for s in (-1, 1): q = skia.Path(); q.addOval(skia.Rect.MakeLTRB(cx - r * f, cy - r, cx + r * f, cy + r)) if s > 0 else None; grid.append((q, LINE, 1.2))
        for f in (-.5, 0, .5): q = skia.Path(); q.moveTo(cx - r, cy + r * f); q.lineTo(cx + r, cy + r * f); grid.append((q, LINE, 1.2))
        low = spline([(100, 10, 1), (90, 60), (62, 84), (10, 92, 1), (10, 130, 1), (120, 130, 1), (120, 10, 1)])
        shape(c, disc, SEA, (low, SEA_D), *grid)
        p = land(i, 10, -1, 104, 82 if two else 97, 3.2 if len(rings(i, .05)) == 1 else 1.8)
        c.save(); c.clipPath(disc, skia.ClipOp.kIntersect, True); q = skia.Path(p); q.offset(2.2, 3.4); fill(c, q, 0x123B7E); c.restore()
        a = skia.Path(p); a.offset(-3.0, -3.6); inner = skia.Op(p, a, skia.PathOp.kDifference_PathOp)      # the side away from the light
        b = skia.Path(p); b.offset(2.0, 2.4); rim = skia.Op(p, b, skia.PathOp.kDifference_PathOp)
        shape(c, p, col, (rim, lt), (inner, dk), w=2.0)
        bow = lambda y, h: (lambda u: y - h * np.sin(np.pi * np.clip(u, 0, 1)))
        if two: fill(c, B.poly((30, 96), (82, 96), (82, 112), (30, 112)), INK); lettering(c, names[0], 26, 86, bow(83, 2.4), bow(101, 2.4), CREAM, col, wdth=108, gap=2.5); lettering(c, names[1], 0, 112, bow(106.5, 4), bow(128, 4), CREAM, col, wdth=92, gap=2.4)
        else: lettering(c, names[0], 0, 112, bow(97, 4), bow(123, 4), CREAM, col, wdth=96, gap=2.5)
    return draw

B.ART.update({k: (art(k), v[3]) for k, v in PLAIN.items()})

def plain(key):
    f = DIR + f'st_{key}_{VERSION}.png'
    if not os.path.exists(f):
        a = np.zeros((900, 900, 4), np.uint8); s = skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(900, 900, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType), a, 3600); B.draw(s.getCanvas(), key, 450, 450, 600); s.flushAndSubmit(); s.makeImageSnapshot().save(f, skia.kPNG)
    return f

if __name__ == '__main__':
    from PIL import Image
    im = Image.new('RGB', (1500, 1150), '#F6F1E7')
    for n, f in enumerate([plain('new_zealand'), plain('ireland'), '/home/user/v2/out/v5/stick-it-in/st_australia.png', '/home/user/v2/out/v4/passport/st_united_kingdom.png']):
        q = Image.open(f).convert('RGBA'); a = q.resize((750, 750)); b = q.resize((330, 330)); 
        if n < 2: im.paste(a, (n * 750, 0), a)
        im.paste(b, (40 + n * 360, 780), b)
    im.save('/home/user/v2/out/v7/stick-it-in/_plain.png')
