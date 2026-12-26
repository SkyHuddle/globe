"""Pull a pin 2 (v8, the lit globe), over the map: Australia under the pin is still slate, with a bright pink edge and a glow; the loupe on Sydney's coast shows the same, let go or cancel."""
from q_pull_a_pin_common import *

LC, LR = (301.8, 326), 82; K = .47; OFF = 26                    # loupe centre and radius in pt; pt per km; the lens leans inland, so names fit on the land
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
    """The loupe's land as a picture: slate over lit hills, as every land not visited, the globe's own recipe. The broad shape is the globe's height map (only about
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
    t = G._hex(G.NEAR['land']) * .92 * np.clip(1 + (form - 1) * 1.1, .74, 1.10)
    return t


def lens():
    """What the loupe shows, as one round picture: the same slate land, the same pink edge and glow as Australia on the ball, the shelf paler toward the shore."""
    n = 6 * LR; a = np.zeros((n, n), np.uint8); f = skia.Surface.MakeRasterDirect(skia.ImageInfo.MakeA8(n, n), a, n); c = f.getCanvas(); c.scale(3, 3); c.translate(LR + OFF, LR); c.drawPath(coast(), paint(T.WHITE)); f.flushAndSubmit(); del f
    d = shore(a.astype(np.float32) / 255, 7.5); out = np.clip(-d, 0, None)[..., None]; deep, shoal = G._hex(G.NEAR['sea']), G._hex(G.NEAR['shoal'])
    img = deep + (shoal - deep) * (np.exp(-out / 60) * .55); k = np.clip(d + .5, 0, 1)[..., None]; img = img + (relief() - img) * k; img = edged(img, d, 8.4, 1.15)
    yy, xx = (np.mgrid[0:n, 0:n] + .5) / 3 - LR; al = np.clip((LR - np.hypot(xx, yy)) * 3 + .5, 0, 1)[..., None] * 255
    return skia.Image.fromarray(np.ascontiguousarray(np.dstack([np.clip(img + .5, 0, 255), al]).astype(np.uint8)), colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)


def loupe(s):
    c = s.c; cx, cy = LC; clip = skia.Path(); clip.addCircle(cx, cy, LR); c.drawCircle(cx, cy + 7, LR + 2, paint(T.BLACK, .50, blur=11)); c.save(); c.clipPath(clip, True)
    c.drawImageRect(lens(), skia.Rect.MakeXYWH(cx - LR, cy - LR, 2 * LR, 2 * LR), skia.SamplingOptions(skia.FilterMode.kLinear)); c.translate(cx, cy); s.changed()
    for n, la, lo in CITIES:
        x, y = km(la, lo); x += OFF; c.drawCircle(x, y, 4.2, paint(INK)); c.drawCircle(x, y, 2.6, paint(T.WHITE)); s.changed(); put(s, n, x - 9, y + 4.3, 'label', WHITE, 'right')
    put(s, 'Sydney', OFF - 14, -8, 'body', WHITE, 'right', strong=True); c.restore()
    c.drawCircle(cx, cy, LR, paint(T.WHITE, stroke=3.4)); c.drawCircle(cx, cy, LR + 2.2, paint(INK, .85, stroke=1)); pin(s, cx + OFF, cy, h=30)


def main():
    g, rest = globe(LANDED); m, line = masks(g, line=6.4); ox, oy = (v / 3 for v in g.project(*SYDNEY)[:2])
    s = on(offered(rest, m, line), g); tokyo(s); place_title(s, 'Sydney', 'Australia, your 20th country')
    H, UP = 46, 13; finger(s, ox + 19, oy + 48); tx, ty = ox, head_y(oy - UP, H) - H / 3.28; a = np.arctan2(ty - LC[1], tx - LC[0])
    s.c.drawLine(LC[0] + np.cos(a) * (LR + 2), LC[1] + np.sin(a) * (LR + 2), tx, ty, paint(T.WHITE, .95, stroke=1.8)); s.changed()        # aims at the loupe's centre
    loupe(s); pin(s, ox, oy - UP, h=H, ground=(ox, oy))
    cancel_target(s); hint(s, 'Let go to add', (MARGIN + RIGHT - 112) / 2, HOME[1] + 6, 'center')
    save(s, OUT + '02-over-the-map.png')


if __name__ == '__main__': main()
