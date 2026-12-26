"""Pull a pin 2, over the map: Australia outlined and lightly tinted under the pin, the loupe on Sydney's coast, let go or cancel."""
from w_pull_a_pin_common import *

LC, LR = (304, 336), 82; K = .47; OFF = 26                    # loupe centre and radius in pt; pt per km; the lens leans inland, so names fit on the land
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


def relief():
    """The loupe's land as a picture: Oceania pink over lit hills, the globe's own recipe. The broad shape is the globe's height map (only about
    16 of its pixels cross the loupe), so the small ridges are invented: a stand-in for real terrain tiles, not a survey."""
    from scenes.globe2 import _tex; n = 6 * LR; h = _tex()['h']; yy, xx = (np.mgrid[0:n, 0:n] + .5) / 3 - LR; H, W = h.shape
    lon = SYDNEY[1] + (xx - OFF) / K / 111.32 / np.cos(np.radians(SYDNEY[0])); lat = SYDNEY[0] - yy / K / 111.2
    base = ndi.map_coordinates(h, [(90 - lat) / 180 * H - .5, (lon + 180) / 360 * W - .5], order=3); base = (base - base.min()) / np.ptp(base)
    rng = np.random.default_rng(11); ridge = np.zeros((n, n)); amp = 1.; warp = [ndi.gaussian_filter(rng.standard_normal((n, n)), 30) * 30 * 26 for _ in 'xy']
    for sig in (30, 15, 7.5, 3.8):                                                                      # valleys run down from the range to the sea, bent a little
        a = ndi.gaussian_filter(rng.standard_normal((n, n)), (sig * .72, sig * 1.25)); a /= a.std()
        a = ndi.map_coordinates(a, np.mgrid[0:n, 0:n] + np.array(warp), order=1, mode='reflect'); ridge += amp * (1 - np.abs(np.tanh(a))) * sig / 30; amp *= .92
    inland = np.clip(base * 1.5, 0, 1) ** .9; z = base * 46 + ridge * 15 * (.22 + .78 * inland); gy, gx = np.gradient(ndi.gaussian_filter(z, 1.3))
    lit = -(-.66 * gx - .75 * gy); lit = lit / np.quantile(np.abs(lit), .97); form = np.clip(1 + .15 * np.tanh(-lit * 1.1) * -1 + .05 * (base - .4), .76, 1.24)[..., None]
    t = (np.array([255, 122, 184], np.float32) * .42 + np.array([232, 212, 178], np.float32) * .58) * form; up = np.clip(form - 1, 0, 1); t = t + (255 - t) * up * .9
    return skia.Image.fromarray(np.dstack([np.clip(t, 0, 255), np.full((n, n), 255)]).astype(np.uint8), colorType=skia.kRGBA_8888_ColorType)


def loupe(s):
    c = s.c; cx, cy = LC; clip = skia.Path(); clip.addCircle(cx, cy, LR); soft = skia.CornerPathEffect.Make(2.2); land = coast(); land.offset(OFF, 0)
    c.drawCircle(cx, cy + 7, LR + 2, paint(T.BLACK, .50, blur=11)); c.save(); c.clipPath(clip, True); c.drawCircle(cx, cy, LR + 1, paint(0xFF0F62B4)); c.translate(cx, cy)
    for w, col in ((46, 0xFF1470C2), (26, 0xFF1B82D0), (11, 0xFF2F9ADF)): c.drawPath(land, paint(col, stroke=w, blur=2.2))        # the shelf, in flat steps
    im = relief(); q = skia.Paint(AntiAlias=True, Shader=im.makeShader(skia.TileMode.kClamp, skia.TileMode.kClamp, skia.SamplingOptions(skia.FilterMode.kLinear), skia.Matrix().setScale(1 / 3, 1 / 3).postTranslate(-LR, -LR))); q.setPathEffect(soft); c.drawPath(land, q)
    q = paint(T.WHITE, stroke=1.4); q.setPathEffect(soft); c.drawPath(land, q); s.changed()
    for n, la, lo in CITIES:
        x, y = km(la, lo); x += OFF; c.drawCircle(x, y, 4.2, paint(INK)); c.drawCircle(x, y, 2.6, paint(T.WHITE)); s.changed(); put(s, n, x - 8, y + 4.3, 'label', INK, 'right')
    put(s, 'Sydney', OFF - 14, -8, 'body', INK, 'right', strong=True); c.restore()
    c.drawCircle(cx, cy, LR, paint(T.WHITE, stroke=3.4)); c.drawCircle(cx, cy, LR + 2.2, paint(INK, .85, stroke=1)); pin(s, cx + OFF, cy, h=30)


def main():
    g, rest = aus(); m, line = masks(g, line=4.2); ox, oy = (v / 3 for v in g.project(*SYDNEY)[:2])
    s = screen(country_glow(rest, m, line, tint=.13), g); place_title(s, 'Sydney', 'Australia, your 20th country')
    finger(s, ox + 5, oy + 42)
    tx, ty = ox, oy - 38; a = np.arctan2(ty - LC[1], tx - LC[0] - 6); s.c.drawLine(LC[0] + np.cos(a) * (LR + 2), LC[1] + np.sin(a) * (LR + 2), tx, ty, paint(T.WHITE, .95, stroke=1.8)); s.changed()
    loupe(s); pin(s, ox, oy, h=34)
    hint(s, 'Let go to add', 201, HOME[1] + 6, 'center')
    glass(s, HOME[0] - 31, HOME[1] - 31, 62, 62); icon(s, 'x', *HOME, 24, WHITE, weight='bold'); s.changed(); hint(s, 'Cancel', HOME[0], HOME[1] - 42, 'center', style='caption', strong=False)
    save(s, OUT + '02-over-the-map.png')


if __name__ == '__main__': main()
