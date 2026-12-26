"""Map tab 7 (v9): the map, closer, in the app's own colours. Portugal and Spain are solid sunflower with the globe's hills and white borders; the country you came for lies on top,
a little larger and brighter, on the three shadows of map-tab/02's Mexico. Names on small white plates that belong to the white pins. The counts stay: it is the same map. One control goes back to the globe.
A flat close-up: the globe's height map is far too coarse here, so ranges and valleys are traced by hand, approximate. The app needs finer height data and one rule for every country's coast.
python3 q_map_tab_7.py [new]        new: draw the land again (about a minute)"""
from q_map_tab_common import *
from w_map_tab_zoom import rings
LAT, LON, CX, CY = 39.56, -8.0, 214., 478.; K = 102.; UP = 1.05; RISE = 4.; Q = float(np.cos(np.radians(LAT))); S2 = 6; W, H = 1206, 2622      # points per degree for the ground; how much larger the lifted country is
MID = (208., 474.)                                           # the point it grows from
P = lambda la, lo: (CX + (lo - LON) * Q * K, CY - (la - LAT) * K)
def PT(la, lo): x, y = P(la, lo); return MID[0] + (x - MID[0]) * UP, MID[1] + (y - MID[1]) * UP - RISE
rgb3 = lambda c: np.array([(c >> 16) & 255, (c >> 8) & 255, c & 255], np.float32) / 255
hx = lambda t: np.array([int(t[i:i + 2], 16) for i in (1, 3, 5)], np.float32) / 255


def raster(polys, proj, stroke=None, fill=True):
    """Coverage at S2 px a point."""
    a = np.zeros((H * 2, W * 2), np.uint8); f = skia.Surface.MakeRasterDirect(skia.ImageInfo.MakeA8(W * 2, H * 2), a, W * 2); c = f.getCanvas(); c.scale(S2, S2); p = skia.Path(); p.setFillType(skia.PathFillType.kEvenOdd)
    for r in polys: x, y = proj(r[:, 1], r[:, 0]); p.addPoly([skia.Point(float(u), float(v)) for u, v in zip(x, y)], fill)
    q = skia.Paint(AntiAlias=True, Color=0xFFFFFFFF)
    if stroke: q.setStyle(skia.Paint.kStroke_Style); q.setStrokeWidth(stroke); q.setStrokeJoin(skia.Paint.kRound_Join); q.setStrokeCap(skia.Paint.kRound_Cap)
    c.drawPath(p, q); f.flushAndSubmit(); del f; return a > 127


def near(iso): return [r for poly in rings(iso) for r in poly if r[:, 0].max() > -12 and r[:, 0].min() < -3 and r[:, 1].max() > 34 and r[:, 1].min() < 44 and max(np.ptp(r[:, 0]) * Q, np.ptp(r[:, 1])) > .05]
L_ = lambda t: np.array([[float(v) for v in q.split(',')][::-1] for q in t.split()])      # 'lat,lon ...' -> (lon, lat)
# the Tagus as one clear estuary: its mouth, the narrows at Lisbon, the wide water behind; and the Sado's. Everything narrower is land at this size.
TAGUS = [(L_('38.64,-9.36 38.67,-9.25 38.685,-9.16 38.70,-9.12'), 6.2), (L_('38.725,-9.075 38.78,-9.04 38.83,-9.015'), 12.)]
SADO_ = [(L_('38.485,-8.94 38.47,-8.84 38.44,-8.76'), 4.8)]


def shape(polys, proj, water=(), k=1., cut=None):
    """Signed distance (points, + inside) to a cleaned outline: inlets narrower than about 3 points closed, spits as thin removed, corners rounded a little, as a die would cut it."""
    m = raster(polys, proj); e = ndi.distance_transform_edt
    if cut: m &= ~raster(cut, proj)                          # the lifted country's own old coast: open water now
    grow = lambda m, r: e(~m) <= r * S2; shrink = lambda m, r: e(m) > r * S2
    m = shrink(grow(m, 2.6), 2.6); m = grow(shrink(m, 1.1), 1.1)
    lab, n = ndi.label(~m); big = np.bincount(lab.ravel()); m |= np.isin(lab, [i for i in range(1, n + 1) if big[i] < 90 * S2 * S2])      # no lakes left behind
    for line, w in water: m &= ~raster([line], proj, w * k, False)
    lab, n = ndi.label(m); big = np.bincount(lab.ravel()); m &= ~np.isin(lab, [i for i in range(1, n + 1) if big[i] < 14 * S2 * S2])
    f = ndi.gaussian_filter(m.astype(np.float32), 1.15 * S2) > .5; d = np.where(f, e(f) - .5, .5 - e(~f)).astype(np.float32) / S2; d = ndi.gaussian_filter(d, 1.2)
    return (d[::2, ::2] + d[1::2, ::2] + d[::2, 1::2] + d[1::2, 1::2]) / 4


cov = lambda d, at=0.: np.clip((d - at) * 3 + .5, 0, 1)      # antialiased: inside by at least `at` points
def band(d, a, b): return cov(d, a) * (1 - cov(d, b))         # between a and b points inside


# ranges (height, half width in degrees) and valleys, traced by hand
RANGES = [(1.0, .16, '40.05,-7.95 40.32,-7.62 40.5,-7.38'), (.55, .14, '40.0,-8.1 39.9,-8.0 39.75,-7.9'), (.75, .13, '41.9,-8.25 41.75,-8.1 41.6,-7.9'), (.75, .12, '41.45,-7.95 41.25,-7.88 41.05,-7.98 40.9,-8.12'), (.6, .14, '41.9,-7.0 41.7,-7.05 41.5,-7.3'), (.55, .13, '40.8,-8.2 40.7,-8.28 40.55,-8.25'),
    (.45, .10, '37.32,-8.62 37.31,-8.45'), (.35, .12, '37.3,-8.1 37.28,-7.75'), (.42, .10, '39.38,-7.42 39.25,-7.3'), (.28, .07, '39.55,-8.85 39.3,-9.0 39.16,-9.05'), (.3, .05, '38.8,-9.42 38.78,-9.36'), (.35, .10, '38.65,-7.65 38.6,-7.45'), (.22, .10, '38.2,-8.55 38.0,-8.5'),
    (.9, .18, '42.2,-6.6 42.35,-6.4 42.7,-6.3'), (.8, .2, '40.3,-6.1 40.27,-5.7 40.35,-5.3'), (.7, .2, '42.3,-7.4 42.55,-7.1'), (.4, .15, '39.5,-5.5 39.3,-5.2'), (.5, .2, '38.1,-6.6 37.95,-6.2 37.95,-5.7'), (.5, .18, '40.3,-6.9 40.25,-6.6'), (.6, .2, '43.1,-5.8 43.05,-5.0'), (.5, .14, '36.7,-5.4 36.55,-5.5')]
VALLEYS = [(.55, .07, '41.14,-8.67 41.09,-8.42 41.13,-8.1 41.16,-7.79 41.19,-7.54 41.13,-7.2 41.03,-6.93 41.25,-6.6 41.49,-6.27 41.45,-5.95'), (.45, .13, '38.86,-9.0 39.12,-8.76 39.23,-8.66 39.4,-8.45 39.46,-8.2'), (.35, .06, '39.46,-8.2 39.5,-7.9 39.65,-7.67 39.66,-7.2 39.72,-6.88 39.82,-6.4 39.8,-6.0'), (.35, .06, '40.15,-8.86 40.2,-8.43 40.3,-8.15 40.42,-7.85'),
    (.35, .06, '37.17,-7.40 37.45,-7.46 37.64,-7.66 38.0,-7.62 38.25,-7.45 38.5,-7.3 38.88,-6.97 38.91,-6.35'), (.3, .12, '38.45,-8.75 38.37,-8.5 38.1,-8.3'), (.35, .06, '41.87,-8.86 42.05,-8.6 42.13,-8.25'), (.4, .15, '36.9,-6.3 37.15,-6.03 37.39,-6.0 37.6,-5.6 37.8,-5.1'), (.3, .05, '40.95,-7.45 40.7,-7.2 40.5,-7.1')]
def _dist(la, lo, line):
    p = L_(line); d = np.full(la.shape, 9., np.float32)
    for a, b in zip(p[:-1], p[1:]):
        u = np.array([(b[0] - a[0]) * Q, b[1] - a[1]]); x, y = (lo - a[0]) * Q, la - a[1]; t = np.clip((x * u[0] + y * u[1]) / max(u @ u, 1e-9), 0, 1); d = np.minimum(d, np.hypot(x - t * u[0], y - t * u[1]))
    return d
def hills():
    """The relief, -1..1, lit from the upper left, over the ground's own projection."""
    yy, xx = np.mgrid[0:H:2, 0:W:2].astype(np.float32); la = LAT - (yy / 3 - CY) / K; lo = LON + (xx / 3 - CX) / K / Q
    rg = np.random.default_rng(11); noise = lambda s: (lambda q: q / q.std())(ndi.gaussian_filter(rg.standard_normal(la.shape).astype(np.float32), s, mode='wrap'))
    la2, lo2 = la + .035 * noise(22) + .014 * noise(8), lo + .045 * noise(22) + .018 * noise(8); z = 0
    for h, w, t in RANGES: z = z + h * np.exp(-(_dist(la2, lo2, t) / w) ** 2 * .8)
    base = np.clip(.10 + .22 * np.clip((la - 39.4) / 1.2, 0, 1), 0, .4); z = z + base
    for h, w, t in VALLEYS: d = _dist(la2, lo2, t); z = z * (1 - .8 * np.exp(-(d / w) ** 2)) - .05 * h * np.exp(-(d / w) ** 2)
    r = 0
    for s, a in ((30, 1.), (15, .58), (7.5, .30)): r = r + a * (1.1 - np.abs(noise(s) + .15 * noise(s / 2))) * s / 30
    z = z * 1.0 + r * (.13 + .34 * np.clip(z, 0, 1)); z = ndi.gaussian_filter(z, 2.2); gy, gx = np.gradient(z); sh = gx * .70 + gy * .72; sh = -sh * -1.; sh /= np.std(sh); return ndi.zoom(np.tanh(sh * .62), 2, order=1)[:H, :W]


def paper(col, hill, k=.27):
    """q_globe's own recipe for hills in a visited colour (tint_relief)."""
    q = 1 + k * 1.55 * hill * .42; d = np.clip(1 - q, 0, .30)[..., None]; up = np.clip(q - 1, 0, .34)[..., None]; c = lin3(col) * (1 - d * np.array([.75, 1.25, 1.4], np.float32)); return c + (1 - c) * up * .42
lin3 = lambda c: np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
srg = lambda c: np.where(c <= .0031308, c * 12.92, 1.055 * np.clip(c, 1e-9, None) ** (1 / 2.4) - .055)


def land():
    pt = near('620'); es = near('724'); ma = near('504') + near('012')
    back = shape(pt + es, P, cut=[L_('41.86,-9.8 41.86,-8.55 41.4,-8.3 37.3,-8.2 37.25,-7.7 36.5,-7.7 36.5,-9.8')]); af = shape(ma, P); top = shape(pt, PT, TAGUS, UP); hill = hills(); E = rgb3(COL['EU']); sm = lambda a, r: ndi.gaussian_filter(a, r * 3, mode='nearest')
    A = np.maximum(cov(back), cov(af)); allw = np.maximum(A, cov(top))
    t = (np.clip(sm(allw, 6) * 1.2, 0, 1) * .5 + np.clip(sm(allw, 20) * 1.15, 0, 1) * .5)[..., None]; img = lin3(hx(MT.SEA)) + (lin3(hx(MT.SHOAL)) - lin3(hx(MT.SEA))) * t * .62      # the sea of the Places tiles, never brighter
    # the ground: Spain (and Portugal's own place under it, never seen), Morocco
    for d, col in ((back, E), (af, rgb3(COL['AF']))):
        a = cov(d)[..., None]; u = np.clip(ndi.shift(sm(cov(d), 1.6), (3.6, 2.2), order=1) * 1.25, 0, 1)[..., None]; img = img * (1 - .42 * u * (1 - a)); img = img * (1 - a) + paper(col, hill) * a
        e = (band(d, -.55, .75) * .92)[..., None]; img = img * (1 - e) + e
    img = srg(img) * (1 - (1 - CALM) * A[..., None])
    # Portugal, risen: three shadows down and to the right, then the country, its raised edge catching the lamp, a white border
    solid = cov(top, -1.15); s_ = lambda sig, dx, dy: ndi.shift(ndi.gaussian_filter(solid, sig), (dy, dx), order=1)
    for sig, dx, dy, k in ((4, 3, 7, .40), (12, 11, 20, .42), (34, 20, 42, .34)): img = img * (1 - k * s_(sig, dx, dy))[..., None]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); h2 = ndi.map_coordinates(hill, [MID[1] * 3 + (yy + RISE * 3 - MID[1] * 3) / UP, MID[0] * 3 + (xx - MID[0] * 3) / UP], order=1, mode='nearest')
    m = cov(top); edge = np.clip(ndi.gaussian_filter(m, 9) - ndi.shift(ndi.gaussian_filter(m, 9), (7, 7), order=1), 0, 1)[..., None]; c = srg(paper(E, h2, .29)) * 1.03; c = np.clip(c + (1 - c) * (.03 + .42 * edge), 0, 1)
    img = img * (1 - m[..., None]) + c * m[..., None]; b = band(top, -1.15, 1.15)[..., None]; img = img * (1 - b) + b
    return (np.clip(img, 0, 1) * 255 + .5).astype(np.uint8)
CALM = .92


def plate(s, words, x, y, side):
    """A city's name: a small white plate at its pin's head, white like the pin, caption size, medium. Touch area as before: pin and plate together, 44 high."""
    w = wide(words, 'caption') + 16; h = 24; x0 = x + 11.5 if side == 'r' else x - 11.5 - w; cy = y - 14.4; p = capsule(x0, cy - h / 2, w, h)
    s.c.drawPath(capsule(x0 + .6, cy - h / 2 + 1.6, w, h), paint(0xFF020812, .30, blur=2.6)); s.c.drawPath(p, paint(WHITE)); s.changed(); put(s, words, x0 + w / 2, cy + 5.2, 'caption', INK, 'center')


def horizon(a, R=3300, top=138):
    """The ball's own lit edge at the top, as on every close-up (map-tab/02, pull-a-pin/06): the globe's code draws an open sea at this size, and its rim, its air and its dark
    sky go over the land. No fade: yellow under a dark veil turns brown, grey or olive."""
    c = dict(cx=603, cy=top * 3 + R, radius=R, lat0=-52, lon0=-141, roll_deg=0); g = q_globe.Globe(1206, 2622, **c); g._cam = c
    b = q_globe.seen(q_globe._picture(g, (), (), land=q_globe.NEAR['sea'], coast=0., borders=0.)); yy, xx = np.mgrid[0:2622, 0:1206].astype(np.float32); inn = R - np.hypot(xx + .5 - c['cx'], yy + .5 - c['cy']); on = np.clip(inn + .5, 0, 1)[..., None]
    light = np.clip(b - b[1000:1100, 560:640].mean((0, 1)), 0, 255) * (1 - smooth(120, 420, inn))[..., None]; a = a * (1 - .20 * np.exp(-np.clip(inn, 0, None) / 60))[..., None]      # the land turns away just before the edge
    return b * (1 - on) + (255 - (255 - a) * (1 - light / 255)) * on


if __name__ == '__main__':
    import sys
    f = SCRATCH + 'portugal-v9.npy'
    if 'new' in sys.argv or not os.path.exists(f): np.save(f, land())
    s = Screen(); s.blit(np.clip(horizon(np.load(f)[..., :3].astype(np.float32)) + .5, 0, 255).astype(np.uint8), 0, 0); s.changed()
    x, y = PT(39.52, -8.22); put(s, 'Portugal', x, y, 'row', INK, 'center'); put(s, 'Spain', 358, 560, 'body', INK, 'center')
    side = dict(Sintra='l', Seville='l'); cs = sorted((q for q in cities() if q['country'] == 'PRT' or q['name'] == 'Seville'), key=lambda q: -q['lat']); assert len(cs) == 7
    XY = {q['name']: tuple(map(float, (P if q['name'] == 'Seville' else PT)(q['lat'], q['lon']))) for q in cs}; XY['Sintra'] = (XY['Sintra'][0] - 3.5, XY['Sintra'][1]); XY['Lisbon'] = (XY['Lisbon'][0] + 1, XY['Lisbon'][1] - .5); print({k: (round(x), round(y)) for k, (x, y) in XY.items()})
    for n, (x, y) in XY.items(): plate(s, n, x, y, side.get(n, 'r'))
    for n, (x, y) in XY.items(): marker(s, x, y, 26)
    one_glass(s); counts_row(s); wheel_button(s); glass(s, 16, 130, 68, 44); icon(s, 'caret-left', 35, 152, 17, WHITE, weight='bold'); icon(s, 'globe-hemisphere-west', 58, 152, 25, WHITE, weight='fill'); s.changed()
    chrome(s, 0); save(s, OUT + '07-zoom-country.png')
