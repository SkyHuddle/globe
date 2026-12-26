"""Provinces and states of any country: the map of an opened country, regions you have been to in its continent's colour, the rest in
the globe's slate with its hills (m_tiles.slate_land). Shapes: sane-topojson world_50m, object `subunits`. A conic projection, so Canada stands as it does in an atlas."""
from q_places_common import *
import q_places_common as Q
import json, functools
from passport.util import _area, world
from scipy import ndimage as ndi

CA = dict(BC='British Columbia', AB='Alberta', SK='Saskatchewan', MB='Manitoba', ON='Ontario', QC='Quebec', NB='New Brunswick', NS='Nova Scotia', PE='Prince Edward Island', NL='Newfoundland and Labrador', YT='Yukon', NT='Northwest Territories', NU='Nunavut')
AU = dict(NS='New South Wales', VI='Victoria', QL='Queensland', SA='South Australia', WA='Western Australia', TS='Tasmania', NT='Northern Territory', CT='Australian Capital Territory')
C = dict(canada=dict(gu='CAN', names=CA, lat0=62, lon0=-93, p=(50, 72), near=('840', '304'), other=('USA',), kind='provinces and territories'),
         australia=dict(gu='AUS', names=AU, lat0=-27, lon0=134, p=(-18, -36), near=('360', '598', '554', '626'), other=(), kind='states and territories'),
         united_states=dict(gu='USA', names={}, lat0=40, lon0=-90, p=(33, 45), near=(), other=('CAN',), kind='states'))
IN = dict(Toronto='ON', Ottawa='ON', Montréal='QC', Québec='QC', Halifax='NS', Banff='AB', Vancouver='BC', Victoria='BC', Sydney='NS')


@functools.lru_cache(None)
def _all():
    d = json.load(open('/home/user/v2/node_modules/sane-topojson/dist/world_50m.json')); sc, tr = np.array(d['transform']['scale']), np.array(d['transform']['translate'])
    arcs = [np.cumsum(np.array(a, float), 0) * sc + tr for a in d['arcs']]
    ring = lambda ids: np.concatenate([(arcs[i] if i >= 0 else arcs[~i][::-1])[(0 if n == 0 else 1):] for n, i in enumerate(ids)])
    def polys(g): return [[ring(r) for r in p] for p in ([g['arcs']] if g['type'] == 'Polygon' else g['arcs'] if g['type'] == 'MultiPolygon' else [])]
    sub = {}
    for g in d['objects']['subunits']['geometries']: sub.setdefault(g['properties'].get('gu'), {}).setdefault(g['id'], []).extend(polys(g))
    lakes = d['objects']['lakes']; lakes = [p for g in lakes.get('geometries', [lakes]) for p in polys(g)]
    return sub, lakes


def dense(r, step=.6):
    """Long straight borders (the 49th and 60th parallels) get points in between, so that they curve with the map."""
    out = [r[:1]]
    for a, b in zip(r[:-1], r[1:]):
        n = int(np.ceil(np.abs(b - a).max() / step)); out.append(a + (b - a) * (np.arange(1, n + 1) / n)[:, None] if n > 1 else b[None])
    return np.concatenate(out)


def conic(lat0, lon0, p):
    """Lambert's conformal conic on a unit sphere: forward and back, in degrees and radii."""
    r = np.radians; a, b = r(p[0]), r(p[1]); t = lambda f: np.tan(np.pi / 4 + f / 2)
    n = np.log(np.cos(a) / np.cos(b)) / np.log(t(b) / t(a)); F = np.cos(a) * t(a) ** n / n; rho = lambda f: F / t(f) ** n; r0 = rho(r(lat0))
    def fwd(la, lo): th = n * r(((np.asarray(lo, float) - lon0) + 180) % 360 - 180); q = rho(r(np.clip(la, -88, 88))); return q * np.sin(th), r0 - q * np.cos(th)
    def back(x, y): s = np.sign(n); q = s * np.hypot(x, r0 - y); th = np.arctan2(s * x, s * (r0 - y)); return np.degrees(2 * np.arctan((F / q) ** (1 / n)) - np.pi / 2), lon0 + np.degrees(th / n)
    return fwd, back


def outline(country, only=None, least=0):
    return [p for k, P in _all()[0][C[country]['gu']].items() if (k in only if only else True) for p in P if _area(p[0]) >= least]


def fit(country, box, only=None, least=.4):
    """Scale and shift so that the regions (all, or `only`) fill box = (x0, y0, x1, y1). Returns project(lat, lon) and its way back, in the box's own points."""
    c = C[country]; f, g = conic(c['lat0'], c['lon0'], c['p']); P = [np.column_stack(f(p[0][:, 1], p[0][:, 0])) for p in outline(country, only, least)]
    a = np.min([q.min(0) for q in P], 0); b = np.max([q.max(0) for q in P], 0); k = min((box[2] - box[0]) / (b[0] - a[0]), (box[3] - box[1]) / (b[1] - a[1]))
    cx, cy = (box[0] + box[2]) / 2 - k * (a[0] + b[0]) / 2, (box[1] + box[3]) / 2 + k * (a[1] + b[1]) / 2
    def pr(la, lo): x, y = f(la, lo); return cx + k * x, cy - k * y
    return pr, lambda x, y: g((x - cx) / k, (cy - y) / k), k


STEP = WO.STEP
def surface(country, w, h, pr, back, been, shades=None, lines=True, edge=1.1, whole=False, speck=.10, lake=.8, least=5, near=(), calm=None, plain=None):
    """w x h points of map at 3x: float RGB. been: region keys in full colour. least: islands under so many square points get no white edge. whole=True: one country, no inner borders (a closed tile).
    near, calm: see m_tiles. plain: the sea is this one colour (0..1 RGB) instead of the long change, for an inset box."""
    S = 3; W_, H_ = int(round(w * S)), int(round(h * S)); c = C[country]; sub, lakes = _all(); yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float32); la, lo = back((xx + .5) / S, (yy + .5) / S)
    def path(polys, tol=0, least=0):
        p = skia.Path(); p.setFillType(skia.PathFillType.kEvenOdd)
        for poly in polys:
            for r in poly: r = dense(r); a, b = pr(r[:, 1], r[:, 0]); p.addPoly([skia.Point(float(u), float(v)) for u, v in zip(a, b)], True)
        return WO._simple(p, tol, least) if tol else p
    def cover(paths, stroke=None):
        a = np.zeros((H_, W_, 4), np.uint8); f = skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(W_, H_, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType), a, W_ * 4); q = f.getCanvas(); q.scale(S, S); P = skia.Paint(AntiAlias=True, Color=0xFFFFFFFF)
        if stroke: P.setStyle(skia.Paint.kStroke_Style); P.setStrokeWidth(stroke); P.setStrokeJoin(skia.Paint.kRound_Join)
        for p in paths: q.drawPath(p, P)
        f.flushAndSubmit(); del f; return a[..., 3].astype(np.float32) / 255
    mix = lambda a, b, t: a * (1 - t[..., None]) + b * t[..., None]; sm = lambda a, r: ndi.gaussian_filter(a, r * S, mode='nearest')
    R = {k: path([p for p in sub[c['gu']][k] if _area(p[0]) > speck or (k == 'PE') or len(sub[c['gu']][k]) == 1]) for k in sub[c['gu']]}; beside = [path([p for p in world()[i] if np.ptp(p[0][:, 0]) < 180 and _area(p[0]) > .05]) for i in c['near'] if i != '840'] + [path([p for P in sub[g].values() for p in P if np.ptp(p[0][:, 0]) < 180]) for g in c['other']]
    A, N = np.minimum(1, cover(R.values()) + cover(R.values(), .5)), cover(beside); V = MT.steps(near, H_, W_); N = N * V; land = np.maximum(A, N); sample, T_ = MT._relief(); f = lambda n: sample(T_[n], np.clip(la, -89, 89).ravel(), ((lo + 180) % 360 - 180).ravel()).reshape(H_, W_)
    tex = np.exp(np.clip(.16 * sm(f('tex'), .7), -.16, .18)); hill = sm(-f('ge') * .66 + f('gn') * .75, .8); hill = hill / (1e-3 + np.std(hill[A > .5])); m = tex * (1 + np.clip(.055 * hill, -.14, .15)); m = np.clip(m / m[A > .5].mean() * 1.01, .76, 1.24); u_, v_ = back(np.float32(w / 2), np.array([h / 2 - 5, h / 2 + 5], np.float32)); slate = MT.slate_land(f, sm, MT.hills(10 / max(1e-3, abs(float(u_[0] - u_[1])))))
    img = MT.water(land, sm, calm, plain)
    img = mix(img, slate, N * (1 if whole else STEP)); img = mix(img, MT._rgb('#C6D2D6'), cover(beside, .7) * .20 * V)
    sh = np.clip(ndi.shift(sm(A, 3), (3 * S, 0), order=1, mode='nearest'), 0, 1) * .40 * (1 - A); img = mix(img, MT._rgb('#04101F'), sh)
    col = MT._rgb('#%06X' % (CONTINENT_COLOUR[country] & 0xFFFFFF))
    def lit(c0, amt): d = np.clip(1 - m, 0, 1)[..., None] * amt; u = np.clip(m - 1, 0, 1)[..., None] * amt; q = c0 * (1 - d * np.array([.58, .88, .98], np.float32)); return np.clip(q + (1 - q) * u * .50, 0, 1)
    B = cover([R[k] for k in been]) if not whole else A
    if not whole and been: B = np.maximum(B, cover([R[k] for k in been], .5) * A)
    img = mix(img, slate, A); img = mix(img, lit(col, 1), B)
    if lines and not whole: img = mix(img, np.ones(3, np.float32), cover([WO._simple(p, .5, 3) for p in R.values()], .75) * .30 * A)
    L = cover([path([p for p in lakes if _area(p[0]) > lake and p[0][:, 1].mean() > 40])]) * (A if country == 'canada' else 1) if country in ('canada', 'united_states') else A * 0
    img = mix(img, MT._rgb(MT.LAKE), L)
    if not whole: img = mix(img, np.ones(3, np.float32), cover([WO._simple(R[k], .7, least) for k in been], 1.25) * .97)
    all_ = [p for P in sub[c['gu']].values() for p in P]; u = None
    for p in R.values(): u = p if u is None else (skia.Op(u, p, skia.PathOp.kUnion_PathOp) or u)
    out = cover([WO._simple(u, .6, least)], edge * 2) * (1 - A); img = mix(img, np.ones(3, np.float32), out * (.97 if whole else .80))
    return np.clip(shades(img) if shades else img, 0, 1)


def show(s, country, key, x, y, w, h, make, r):
    im = MT._cached((country, key, (w, h)), make); MT._lay(s, im, x, y, w, h, r, 0)


def home_map(s, y, h, country='united_states', key='IL', box=None, x=X, w=W, melt=(84, 262)):
    """The Home card's ground (Settings, price): one region lit, all round it slate, which melts over `melt` into the plain sea where the words stand. Returns project(lat, lon) on the screen."""
    box = box or (214, 66, 330, h - 8); pr, back, _ = fit(country, box, only=(key,)); c = C[country]
    def shades(img):
        own = ndi.gaussian_filter(ndi.maximum_filter(((img[..., 0] > .8) & (img[..., 0] - img[..., 1] > .3)).astype(np.float32), 7), 1.2); px = (np.arange(img.shape[1]) + .5) / 3; v = np.clip((px - melt[0]) / (melt[1] - melt[0]), 0, 1)
        t = ((1 - v ** 3 * (v * (6 * v - 15) + 10))[None] * (1 - own))[..., None]; return img * (1 - t) + MT.sea_rgb(*img.shape[:2]) * t      # one long, even change: no edge anywhere in it
    show(s, country, f'home-{key}{h:g}{box}{melt}', x, y, w, h, lambda: surface(country, w, h, pr, back, (key,), shades, edge=1.0), RADIUS.card)
    return lambda la, lo: tuple(float(v) + d for v, d in zip(pr(la, lo), (x, y)))


@functools.lru_cache(None)
def _mark(country, key):
    c = C[country]; P = [q for q in _all()[0][c['gu']][key]]; m = max(_area(q[0]) for q in P); f, _ = conic(c['lat0'], c['lon0'], c['p'])
    R = [np.column_stack(f(d[:, 1], d[:, 0])) * (1, -1) for d in (dense(q[0]) for q in P if _area(q[0]) > m * .05)]; a = np.min([r.min(0) for r in R], 0); b = np.max([r.max(0) for r in R], 0)
    return [r - (a + b) / 2 for r in R], b - a, sum(abs(np.dot(r[:, 0], np.roll(r[:, 1], 1)) - np.dot(r[:, 1], np.roll(r[:, 0], 1))) / 2 for r in R)


def region_mark(s, country, key, cx, cy, area=430, most=29, col=None):
    R, (w, h), a = _mark(country, key); z = min((area / a) ** .5, most / w, most / h); p = skia.Path()
    for r in R: p.addPoly([skia.Point(float(u), float(v)) for u, v in r * z + (cx, cy)], True)
    s.c.drawPath(WO._simple(p, .35, 1.2), paint(col or CONTINENT_COLOUR[country])); s.changed()


# ---- Canada wherever a tile, a card or a small map draws it whole: the same conic, or the far north would be three times too wide ------------
def canada_map(w, h, lat, lon, k, cx, cy, line=1.6, near=None):
    """m_tiles._map for Canada: (lat, lon) stands at (cx, cy), k points to a degree of latitude there. Picture and project(lat, lon)."""
    c = C['canada']; f, g = conic(c['lat0'], c['lon0'], c['p']); u, v = map(float, f(lat, lon)); K = k * 180 / np.pi
    def pr(la, lo): x, y = f(la, lo); return cx + K * (x - u), cy - K * (y - v)
    return surface('canada', w, h, pr, lambda x, y: g(u + (x - cx) / K, v - (y - cy) / K), (), whole=True, edge=line / 2, near=near), pr


def _fitted(s, key, x, y, w, h, box, edge, near, r, dim=0.):
    pr, back, _ = fit('canada', box); im = MT._cached(('canada', key, (w, h, tuple(round(b, 2) for b in box), edge), near), lambda: surface('canada', w, h, pr, back, (), None, whole=True, edge=edge, near=near)); MT._lay(s, im, x, y, w, h, r, dim)
    return lambda la, lo: tuple(float(v) + d for v, d in zip(pr(la, lo), (x, y)))


def canada_bar(s, y, h=BAR_H, x=X, w=W, words=None, line=None):
    """The closed tile: plain sea under the words, the country at the right."""
    right = w - 13; span = min(104 * h / 88, right - (Q.TX + (words or 118) + 12)); x0 = right - span
    return _fitted(s, f'conic{w:g}x{h:g}', x, y, w, h, (x0, 5, right, h - 5), line / 2 if line else .8, Q.coming('canada', x0), RADIUS.card)


def canada_tile(s, x, y, w, h, radius=None, dim=0.):
    """m_tiles.tile: a thumbnail, or a v7 bar."""
    r = radius if radius is not None else (RADIUS.card if h >= 60 else RADIUS.tile); z = h / 78
    if w / h <= 2.6: return _fitted(s, f'conic{w:g}x{h:g}s', x, y, w, h, (w * .04, h * .07, w * .96, h * .93), .55 if h < 60 else .8, None, r, dim)
    return _fitted(s, f'conic{w:g}x{h:g}w', x, y, w, h, (w - 132 * z, 5 * z, w - 34 * z, h - 5 * z), .8, (('x', w - 180 * z, w - 118 * z),), r, dim)


def canada_open(s, x, y, w, h, pins=True, box=None, near=None):
    """m_tiles.tile_open: Canada whole in `box`; its neighbours melt into the sea under the head and towards the words."""
    box = box or (w * .5, 104, w - 18, h - 70)
    pr = _fitted(s, f'conicopen{w:g}x{h:g}', x, y, w, h, box, 1.2, near or (('x', box[0] - 8, box[0] + 66), ('y', 40, 120)), RADIUS.card)
    if pins:
        for u, v in sorted((pr(q['lat'], q['lon']) for q in tile_cities('canada')), key=lambda t: t[1]): pin(s, u, v)
    return pr
