"""Map tab 7: the map, closer. Portugal in the land drawing of the map tiles' opened country (same water, same yellow, same white edge), with the
finer coast that a full screen needs. City names on small dark chips. The counts stay: it is the same map. One control goes back to the globe."""
from y_map_tab_common import *
from w_map_tab_zoom import rings
from scenes.globe2 import EARTH
from PIL import Image
LAT, LON, K, CX, CY = 39.56, -8.0, 107., 210., 474.              # points per degree of latitude; Portugal between the back control and the bar
Q = float(np.cos(np.radians(LAT))); NEAR = {'724': COL['EU'], '504': COL['AF']}      # neighbours you have also visited: their continent's colour, quieter hills
P = lambda la, lo: (CX + (lo - LON) * Q * K, CY - (la - LAT) * K)
rgb = lambda c: np.array([(c >> 16) & 255, (c >> 8) & 255, c & 255], np.float32) / 255


def land():
    W, H = 1206, 2622; S = 3
    def path(iso):
        p = skia.Path(); p.setFillType(skia.PathFillType.kEvenOdd)
        for poly in rings(iso):
            for r in poly:
                x, y = P(r[:, 1], r[:, 0])
                if x.max() < -60 or x.min() > 462 or y.max() < -60 or y.min() > 934 or (np.ptp(x) < 3 and np.ptp(y) < 3): continue
                p.addPoly([skia.Point(float(u), float(v)) for u, v in zip(x, y)], True)
        return p
    def cover(paths, stroke=None):
        s = Screen(); s.c.clear(0xFF000000)
        for p in paths: s.c.drawPath(p, skia.Paint(AntiAlias=True, Color=0xFFFFFFFF, **(dict(Style=skia.Paint.kStroke_Style, StrokeWidth=stroke, StrokeJoin=skia.Paint.kRound_Join) if stroke else {})))
        s.changed(); return s.snapshot()[..., 0].astype(np.float32) / 255
    me = path('620'); rest = {i: path(i) for i in ('724', '504', '012')}; A, R = cover([me]), cover(rest.values()); all_ = np.maximum(A, R); sm = lambda a, r: ndi.gaussian_filter(a, r * S, mode='nearest')
    # water: m_tiles' three blues, the paler shelf along the coast
    t = (np.clip(sm(all_, 5) * 1.25, 0, 1) * .55 + np.clip(sm(all_, 14) * 1.1, 0, 1) * .45)[..., None]; h = MT._rgb
    deep, mid, shoal = h('#10407F'), h('#14579F'), h('#1676B8'); img = np.where(t < .5, deep + (mid - deep) * t * 2, mid + (shoal - mid) * (t * 2 - 1))
    img = img * (1 - R[..., None]) + h('#41585C') * R[..., None]
    # hills: the height map, lit from the north-west, at the depth the tiles use
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); la = LAT - (yy / S - CY) / K; lo = LON + (xx / S - CX) / K / Q
    z = np.asarray(Image.open(os.path.join(EARTH, 'earth-topology.png')).convert('L'), np.float32) / 255; n, w = z.shape
    z = ndi.map_coordinates(z, [(90 - la) / 180 * n - .5, (lo + 180) / 360 * w - .5], order=3, mode='nearest'); z = sm(z, 1.5)
    gy, gx = np.gradient(sm(z, .8)); sh = (gx * .75 + gy * .66); sh /= np.std(sh[A > .5]); rough = np.clip(sm(np.abs(sh), 10), 0, 1.6) / 1.6
    rg = np.random.default_rng(5); f = 0
    for k, a in ((26, 1.), (12, .6), (6, .34)): q = ndi.gaussian_filter(rg.standard_normal((H // 2, W // 2)).astype(np.float32), k); q /= q.std(); f = f + a * (1 - np.abs(q)) * k
    f = ndi.zoom(f, 2, order=1)[:H, :W]; gy, gx = np.gradient(sm(f, .7)); fine = gx * .75 + gy * .66; fine /= np.std(fine)
    m = 1 + np.clip(.045 * sh + .050 * fine * (.25 + rough), -.17, .15)
    for i, col in NEAR.items():                              # same colour, hills at two fifths, a thinner white edge: visited too, but not the one you opened
        q = cover([rest[i]])[..., None]; k = 1 + (m - 1) * .4; dn, up = np.clip(1 - k, 0, 1)[..., None], np.clip(k - 1, 0, 1)[..., None]
        g = rgb(col) * (1 - dn * np.array([.58, .88, .98], np.float32)); img = img * (1 - q) + (g + (1 - g) * up * .5) * q
    e = (cover([rest[i] for i in NEAR], 1.5) * (1 - A))[..., None] * .85; img = img * (1 - e) + e
    st = 1.5; c = np.clip(ndi.shift(sm(A, 2.2 * st), (2.4 * S * st, 0), order=1, mode='nearest'), 0, 1)[..., None] * .42 * (1 - A[..., None]); img = img * (1 - c) + h('#04101F') * c
    d, u = np.clip(1 - m, 0, 1)[..., None], np.clip(m - 1, 0, 1)[..., None]; c = rgb(COL['EU']) * (1 - d * np.array([.58, .88, .98], np.float32)); c = c + (1 - c) * u * .50
    img = img * (1 - A[..., None]) + np.clip(c, 0, 1) * A[..., None]; e = (cover([me], 4.2) * (1 - A) * np.clip(1 - 2.2 * np.clip(sm(A, 1.6) - .62, 0, 1), 0, 1))[..., None] * .97; img = img * (1 - e) + e
    return (np.clip(img, 0, 1) * 255 + .5).astype(np.uint8)


def chip(s, words, x, y, side):
    """A city's name on a small dark plate beside its pin's head: never on the bare land. The touch area is the pin and the chip together, 44 high."""
    w = wide(words, 'caption', True) + 20; h = 28; x0 = x + 13 if side == 'r' else x - 13 - w; cy = y - 14
    s.c.drawPath(capsule(x0, cy - h / 2 + 1, w, h), paint(T.BLACK, .30, blur=3)); s.c.drawPath(capsule(x0, cy - h / 2, w, h), paint(0xFF14161B, .92)); s.changed(); put(s, words, x0 + w / 2, cy + 5.4, 'caption', align='center', strong=True); return x0, w


def pin(s, x, y, h=24):
    from r2_04_zoom_country import pin_big
    z = h / (7.2 * 3.05 + 1.6); s.c.save(); s.c.translate(x, y); s.c.scale(z, z); pin_big(s, 0, 0, r=7.2); s.c.restore(); s.changed()


if __name__ == '__main__':
    import sys
    f = SCRATCH + 'portugal_tile_3.npy'
    if 'new' in sys.argv or not os.path.exists(f): np.save(f, land())
    s = Screen(); s.blit(np.load(f), 0, 0); s.changed(); clear = T.rgba(GROUND, 0)
    s.c.drawRect(skia.Rect.MakeWH(402, 190), paint(shader=linear(0, 0, 0, 190, [GROUND, T.rgba(GROUND, .97), T.rgba(GROUND, .90), T.rgba(GROUND, .34), clear], [0, .52, .68, .86, 1]))); s.changed()
    put(s, 'Portugal', 190, 478, 'row', INK, 'center'); put(s, 'Spain', 356, 560, 'body', T.rgba(INK, .82), 'center')
    side = dict(Sintra='l', Seville='l'); cs = sorted((q for q in cities() if q['country'] == 'PRT' or q['name'] == 'Seville'), key=lambda q: -q['lat']); assert len(cs) == 7
    XY = {q['name']: tuple(map(float, P(q['lat'], q['lon']))) for q in cs}; print({k: (round(x), round(y)) for k, (x, y) in XY.items()})
    for n, (x, y) in XY.items(): chip(s, n, x, y, side.get(n, 'r'))
    for n, (x, y) in XY.items(): pin(s, x, y)
    counts_row(s); wheel_button(s); glass(s, 16, 130, 68, 44); icon(s, 'caret-left', 35, 152, 17, WHITE, weight='bold'); icon(s, 'globe-hemisphere-west', 58, 152, 25, WHITE, weight='fill'); s.changed()
    chrome(s, 0); save(s, OUT + '07-zoom-country.png')
