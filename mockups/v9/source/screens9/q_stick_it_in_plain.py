"""The plain sticker, v9: any country without a drawing yet, from border data alone. No globe behind it any more.
The country itself is the picture: large, in its continent's colour, a thick piece with a lit edge and a dark side, lying on a pale shelf of sea; two raised steps of relief, as in a map cut from card,
and the app's own marker standing on the capital. The name is in the set's chunky letters; style_b's vinyl code cuts and laminates it like every other sticker.
Importing this puts the new recipe into y_stick_it_in_plain (whose cache name, plain() and format stay), so nothing else has to change."""
import sys, math; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
import numpy as np, skia
from functools import lru_cache
from scipy import ndimage as ndi
import y_stick_it_in_plain as P
from y_stick_it_in_plain import rings, soft, lettering, TONE, PLAIN
import style_b as B
from style_b import INK, CREAM, circ, line, fill, shape, spline, poly
VERSION = 14
BESIDE = dict(ireland=('826', (-8.5, -5.2, 53.9, 55.5)))      # land on the same island that is another country's: shown low and pale, so the island keeps its shape
CAPITAL = dict(new_zealand=(174.78, -41.29), ireland=(-6.26, 53.35))
SEA, SEA_L, SEA_D = 0x9FD8F7, 0xD6F0FD, 0x6DBBEA

# every sum of shapes is done on a fine raster (skia's path sums trip on coastlines) and read back as a smooth line
K, O_, N = 14, -34., 180
def mask(p): m = np.zeros((N * K, N * K), np.uint8); c = skia.Surface.MakeRasterDirect(skia.ImageInfo.MakeA8(N * K, N * K), m, N * K).getCanvas(); c.scale(K, K); c.translate(-O_, -O_); c.drawPath(p, skia.Paint(AntiAlias=False)); return m > 0
def path(m, sig=.22):
    if not m.any(): return skia.Path()
    dt = ndi.distance_transform_edt; return B.outline(ndi.gaussian_filter(np.where(m, dt(m) - .5, .5 - dt(~m)).astype(np.float32), sig * K), K, O_, O_)
def off(m, dx, dy): return ndi.shift(m.astype(np.uint8), (round(dy * K), round(dx * K)), order=0) > 0
def grow(m, r): return ndi.distance_transform_edt(~m) <= r * K
def shut(m, r): return ndi.distance_transform_edt(grow(m, r)) > r * K
def sweep(m, dx, dy, n=24): return np.any([off(m, dx * i / n, dy * i / n) for i in range(n + 1)], 0)
def both(a, b): return path(mask(a) & mask(b), .1)

def land(key, x0, y0, x1, y1, fatten):
    """The country fitted into a box, and the projection that did it."""
    i = PLAIN[key][0]; from passport.util import world, _area
    P_ = sorted((p[0] for p in world()[i]), key=lambda r: -_area(r)); mid = P_[0].mean(0); q = math.cos(math.radians(mid[1])); R = rings(i, .02); a = np.concatenate(R); lo, hi = a.min(0), a.max(0)
    k = min((x1 - x0) / (hi[0] - lo[0]), (y1 - y0) / (hi[1] - lo[1])); o = np.array([(x0 + x1) / 2, (y0 + y1) / 2]) - (lo + hi) / 2 * k
    p = [soft(r * k + o, sig=2.4 if len(r) > 60 else 1.2) for r in R]; m = np.any([mask(q) for q in p], 0)
    n = np.zeros_like(m)
    if key in BESIDE:
        w, (a0, a1, b0, b1) = BESIDE[key]
        for r in (r[0] for r in world()[w]):
            c_ = r.mean(0)
            if a0 < c_[0] < a1 and b0 < c_[1] < b1 and _area(r) > .02: n |= mask(soft(np.c_[(r[:, 0] - mid[0]) * q, -(r[:, 1] - mid[1])] * k + o, sig=2.4))
    lon, lat = CAPITAL[key]; return grow(m, fatten), n, (np.array([(lon - mid[0]) * q, -(lat - mid[1])]) * k + o)

def smooth(m, r): return shut(~shut(~m, r), r)
def tiers(M):
    """The land's relief: two raised steps, as in a map cut from layers of card. How far in they lie follows from how wide the country is."""
    d = ndi.distance_transform_edt(M) / K; w = d.max(); return [smooth(d > w * f, .9) for f in (.36, .70)]
def B_shade(c, k=.80): return int((c >> 16 & 255) * k) << 16 | int((c >> 8 & 255) * k) << 8 | int((c & 255) * k)
def mix(a, b, k): return sum(int((a >> n & 255) * (1 - k) + (b >> n & 255) * k) << n for n in (16, 8, 0))

def marker(c, x, y, r):
    """The map's teardrop, its point on (x, y)."""
    h = r * 2.6; p = skia.Path(); cy = y - h + r; a = math.asin(r / (h - r)); q = (r * math.cos(a), r * math.sin(a)); p.moveTo(x, y); p.lineTo(x - q[0], cy + q[1]); p.arcTo(skia.Rect.MakeLTRB(x - r, cy - r, x + r, cy + r), 180 - math.degrees(a), 180 + 2 * math.degrees(a), False); p.close()
    sh = skia.Path(); sh.addOval(skia.Rect.MakeLTRB(x - r * .75, y - r * .22, x + r * .75, y + r * .36)); fill(c, sh, INK)
    sd = skia.Path(); sd.addRect(skia.Rect.MakeLTRB(x + r * .28, cy - r * 2, x + r * 2, y + 2)); shape(c, p, 0x3F55E0, (both(sd, p), 0x2838B4), w=2.2); fill(c, circ(x, cy, r * .44), 0xFFFFFF)

@lru_cache(None)
def parts(key):
    """Every flat piece of the picture, worked out once: [(path, colour)], the coast, the capital."""
    i, cont, names, _ = PLAIN[key]; col, dk, lt = TONE[cont]; two = len(names) > 1; T = 4.6                       # T: how thick the piece is
    M, near, cap = land(key, *((12, -8, 100, 80) if two else (18, -4, 94, 90)), .9 if two else .6); bm = sweep(M, .9, T); sm = shut(grow(bm | near, 5.4), 9); L_ = []
    shelf = [(path(sm & ~off(sm, 2.6, 3.2)), SEA_L), (path(sm & ~off(sm, -2.2, -3.0)), SEA_D)]
    if near.any(): nb = sweep(near, .5, 1.8); L_ += [(path(grow(nb, .9)), INK), (path(nb), 0xB9AE94), (path(near), 0xEFE6CF)]
    L_ += [(path(grow(bm, 1.05)), INK), (path(bm), B_shade(dk, .74)), (path(M), col), (path(M & ~off(M, -2.6, -3.0)), dk), (path(M & ~off(M, 1.7, 2.1)), lt)]
    for i, q in enumerate(tiers(M)):                            # each step: its shadow on the one below, its top, its lit edge
        if q.any(): L_ += [(path(sweep(q, .8, 2.4) & M), mix(dk, INK, .10)), (path(q), mix(col, lt, (.45, .95)[i])), (path(q & ~off(q, .9, 1.2)), mix(lt, 0xFFFFFF, .35))]
    return path(sm, .5), shelf, L_, path(M), cap
def art(key):
    _, cont, names, _ = PLAIN[key]; col = TONE[cont][0]; two = len(names) > 1
    def draw(c):
        shelf, tones, L_, coast, cap = parts(key); shape(c, shelf, SEA, *tones)
        for q, k in L_: fill(c, q, k)
        line(c, coast, w=1.5); marker(c, cap[0], cap[1], 8.2); bow = lambda y, h: (lambda u: y - h * np.sin(np.pi * np.clip(u, 0, 1)))
        if two: fill(c, poly((26, 94), (86, 94), (86, 112), (26, 112)), INK); lettering(c, names[0], 22, 90, bow(81, 2.4), bow(100, 2.4), CREAM, col, wdth=108, gap=2.5); lettering(c, names[1], 0, 112, bow(105.5, 4), bow(127, 4), CREAM, col, wdth=92, gap=2.4)
        else: lettering(c, names[0], 0, 112, bow(95, 4), bow(122, 4), CREAM, col, wdth=96, gap=2.5)
    return draw
P.VERSION = VERSION; P.art = art; B.ART.update({k: (art(k), v[3]) for k, v in PLAIN.items()})
if __name__ == '__main__':
    from PIL import Image
    im = Image.new('RGB', (1500, 1150), '#F6F1E7')
    P.DIR = '/tmp/s-passport/'; import os
    for k in PLAIN: f = P.DIR + f'st_{k}_{VERSION}.png'; os.path.exists(f) and os.replace(f, f + '.old')
    D = '/home/user/v2/out/v9/stickers/9/'
    for n, f in enumerate([P.plain('new_zealand'), P.plain('ireland'), D + 'st_australia.png', D + 'st_united_kingdom.png', D + 'st_new_zealand_10.png', D + 'st_ireland_10.png']):
        q = Image.open(f).convert('RGBA'); a = q.resize((750, 750)); b = q.resize((330, 330), Image.LANCZOS)
        if n < 2: im.paste(a, (n * 750, 0), a)
        im.paste(b, (n * 245 - 20, 780), b)
    im.save('/tmp/s-passport/plain.png')
