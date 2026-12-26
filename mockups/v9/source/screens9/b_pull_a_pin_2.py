"""Pull a pin 2, over the map: Australia lit under the pin, the loupe on Sydney's coast, let go or cancel."""
from b_pull_a_pin_common import *

LC, LR = (287, 309), 100; K = .70                    # loupe centre and radius in pt; pt per km
CITIES = (('Newcastle', -32.927, 151.776), ('Wollongong', -34.424, 150.893))


def coast():
    """Australia from the 1:10m borders (the globe itself uses 1:50m), rounded by a hair, in pt from Sydney."""
    from scenes.globe2 import _topo, _polys
    d, arcs = _topo('world-atlas/countries-10m.json'); p = skia.Path(); p.setFillType(skia.PathFillType.kEvenOdd)
    for q in d['objects']['countries']['geometries']:
        if q.get('id') != '036': continue
        for poly in _polys(q):
            for r in poly:
                R = np.concatenate([arcs[i] if i >= 0 else arcs[~i][::-1] for i in r]); x, y = km(R[:, 1], R[:, 0]); near = (np.abs(x) < 320) & (np.abs(y) < 320)
                if not near.any(): continue
                p.addPoly([skia.Point(float(a), float(b)) for a, b in zip(np.clip(x, -900, 900), np.clip(y, -900, 900))], True)
    return p


def km(lat, lon): return (lon - SYDNEY[1]) * 111.32 * np.cos(np.radians(SYDNEY[0])) * K, -(lat - SYDNEY[0]) * 111.2 * K


def loupe(s):
    c = s.c; cx, cy = LC; clip = skia.Path(); clip.addCircle(cx, cy, LR); soft = skia.CornerPathEffect.Make(2.2); land = coast()
    c.drawCircle(cx, cy + 9, LR + 3, paint(T.BLACK, .55, blur=13)); c.save(); c.clipPath(clip, True); c.drawCircle(cx, cy, LR + 1, paint(0xFF0F62B4)); c.translate(cx, cy)
    for w, col in ((58, 0xFF1470C2), (34, 0xFF1B82D0), (15, 0xFF2F9ADF)):                                  # the shelf, in flat steps
        q = paint(col, stroke=w, blur=2.2); c.drawPath(land, q)
    q = paint(PINK); q.setPathEffect(soft); c.drawPath(land, q)
    c.save(); c.clipPath(land, True); q = paint(0xFFE0559A, .55, stroke=9, blur=3.2); c.drawPath(land, q); c.restore()
    q = paint(T.WHITE, stroke=1.5); q.setPathEffect(soft); c.drawPath(land, q)
    for n, la, lo in CITIES:
        x, y = km(la, lo); c.drawCircle(x, y, 4.8, paint(INK)); c.drawCircle(x, y, 3.0, paint(T.WHITE)); s.changed(); sea = n == 'Wollongong'; text(s, n, x + (15 if sea else -10), y + 4.7, size=14, weight='semibold', color=T.WHITE if sea else INK, align='left' if sea else 'right', **MONA)
    text(s, 'Sydney', -19, -8, size=19, color=INK, align='right', tracking_em=-.01, **BIG); c.restore()
    c.drawCircle(cx, cy, LR, paint(T.WHITE, stroke=4)); c.drawCircle(cx, cy, LR + 2.6, paint(INK, .85, stroke=1.2)); pin_big(s, cx, cy, r=12); s.changed()


def main():
    g, rest = aus(); g, lit = aus(('AUS',)); m, line = masks(g, line=3.4); ox, oy = (v / 3 for v in g.project(*SYDNEY)[:2]); print('Sydney', ox, oy)
    img = rest.astype(np.float32) * .66; pink = np.array([255, 122, 184], np.float32)
    halo = np.clip(ndi.gaussian_filter(m, 17) * 1.5, 0, 1) * (1 - m); img += (pink - img) * (halo * .62)[..., None]                    # a soft edge, light on the sea
    inside = ndi.gaussian_filter(m, 9); top = lit.astype(np.float32); img += (top - img) * (m * (.60 + .25 * np.clip((inside - .5) * 2, 0, 1)))[..., None]
    e = np.clip(ndi.gaussian_filter(line, 1.6) * 1.3, 0, 1); img += (np.array([255, 214, 233], np.float32) - img) * (e * .85)[..., None]
    s = screen(img, g); text(s, 'Sydney', 201, 103, size=48, tracking_em=-.028, align='center', **BIG)
    text(s, 'Australia, your 20th country', 201, 130, size=18, width='semiexpanded', weight='semibold', align='center', color=PINK)
    finger(s, ox + 5, oy + 40)
    a = np.arctan2(oy - LC[1], ox - LC[0]); s.c.drawLine(LC[0] + np.cos(a) * (LR + 3), LC[1] + np.sin(a) * (LR + 3), ox, oy - 38, paint(T.WHITE, .95, stroke=2)); s.changed()
    loupe(s); pin_big(s, ox, oy, r=12); s.changed()
    nav.dark_glass(s, 16, 782, 288, 64, tint=.55); text(s, 'Let go to add Sydney', 160, 820.5, size=20, align='center', tracking_em=-.005, **BIG)
    nav.dark_glass(s, HOME[0] - 32, 782, 64, 64, tint=.55); s.c.drawCircle(*HOME, 25, paint(T.WHITE, .50, stroke=2)); icon(s, 'x', *HOME, 21, T.WHITE)
    save(s, OUT + '02-over-the-map.png')


if __name__ == '__main__': main()
