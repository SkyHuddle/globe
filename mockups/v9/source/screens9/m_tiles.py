"""MAP TILES: the one drawing of a country bar or card as a piece of the map. Import it, do not edit it.

v9 LOOK (every map drawn by this module, q_places_regions and w_places_open_common)
  SEA -> FAR      one bright sea: #0F3C78 at the left edge, changing over the whole width to #13498F at the right; SHOAL #1874B6 at the shores.
                  No dark veil lies over a tile. Nothing else may be painted under words: use sea_rgb() / Q.sea_card() for a plain piece of the same sea.
  slate()         land you have not been to: q_globe.LOOK['land'], read at run time, in the light it has on the ball; slate_land() gives it the globe's hills.
  near=, calm=    how much of the neighbours' land, and of the pale shore, shows: a tuple of steps (axis, from, to) that are multiplied, 0 at `from` and 1 at
                  `to`, in points: (('x', 178, 252), ('y', 40, 120)); a bare number scales everything. This is how land melts into the sea before the words.

    import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
    from u_kit import *
    from m_tiles import *            # only the names below come in, so it never replaces a kit name

`country` is a vinyl.py key: united_states, united_kingdom, costa_rica, ... australia. Points everywhere; y is the top.

THE FIVE THE BRIEF NAMES
  tile(s, country, x, y, w, h, *, radius=None, dim=0.0)      the map surface only, clipped to a rounded box. dim 0..1 sinks it to the ground.
                                                              Also returns project(lat, lon) -> (x, y) on the screen, for a pin.
  tile_open(s, country, x, y, w, h, *, pins=True, box=None) -> project(lat, lon) = (x, y) on the screen
        the taller map of an opened country, a white teardrop pin per visited city. box = (x0, y0, x1, y1) inside the card, where the
        country and its pins must fit; default the right half, from 104 below the top to 70 above the bottom.
  FRAMING[country] = dict(lat, lon, k, cx, line)              what a 370 x 78 bar shows: the centre, points per degree of latitude, where
                                                              that centre sits across the bar, and the white edge's stroke (half of it shows, outside).
  CONTINENT_COLOUR[country]                                   0xFFRRGGBB, the kit's six
  sticker(s, country, cx, cy, size)                           Real vinyl sticker, its visible outline fitted into a size x size square

ALSO HERE, so every flow draws the same bar
  tile_bar(s, country, y, facts=None, *, x=16, w=370, h=78, dim=0.0, chevron='down', tag=None)      a whole bar: tile, sticker, name, facts, chevron
        chevron: 'down' (opens in place) | 'right' (goes somewhere) | None.  facts=None uses facts_line(country).
  facts_line(country) -> '6 cities · Nov 2026'                city count and last visit, from the sample data
  tile_name(country), tile_cities(country), TILE_H = 78, TILE_GAP = 6

LAYOUT OF A 370 x 78 BAR (points from its own left and top)
  sticker     centre (48, 39), size 66: x 15..81. Nothing else is there.
  words       start at x 94. Name in the kit's `row`, baseline 35. Facts in `caption`, baseline 57, white. The longest name ends near x 251.
  plain sea   up to x 175; the neighbours' land comes in between there and x 274. Keep every word left of 256.
  the country centred near x 290, inside x 234..340
  chevron     centre (346, 39), white on a 26 ink disc, the same place on every bar. The whole bar is the touch target.
  radius      kit card radius (28) by default for bars and cards; tiles under 60 high use the kit's 12.
OTHER SIZES   wide (w/h over 2.6): the same picture scaled by its height, the country kept near the right end, the plain sea at the left kept.
              squarer (a swatch or thumbnail): the country centred and fitted, land all round.
LAYOUT OF tile_open   plain sea across the top 96 for the sticker (centre 48, 48, size 72) and words from x 94; the country in `box`.
Tiles are cached as PNGs in /home/user/v2/out/v9/tiles/ (q_places_common: out/v9/places-tab/tiles/). No globe is rendered: border data and the relief map only.
"""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
import functools, hashlib, os
import numpy as np, skia
from PIL import Image
from scipy import ndimage as ndi
from passport.util import world, ISO as _WID, CONT as _CONT, _area
from scenes.world_data import cities, trips_2026
from screens.r2_04_zoom_country import pin_big as _pin_big
import u_kit as K

__all__ = 'tile tile_open tile_bar FRAMING CONTINENT_COLOUR sticker facts_line tile_name tile_cities TILE_H TILE_GAP'.split()
CACHE = '/home/user/v2/out/v9/tiles/'; os.makedirs(CACHE, exist_ok=True); _KEEP = '/home/user/v2/out/v7/tiles/'      # _KEEP is only read: the height map
VERSION = 13                                                 # raise it when the drawing changes: old PNGs are then ignored
TILE_H, TILE_GAP = 78, 6
_ISO = dict(united_states='USA', canada='CAN', mexico='MEX', costa_rica='CRI', bahamas='BHS', colombia='COL', peru='PER', brazil='BRA', united_kingdom='GBR',
            france='FRA', iceland='ISL', italy='ITA', spain='ESP', portugal='PRT', netherlands='NLD', germany='DEU', greece='GRC', morocco='MAR', japan='JPN', australia='AUS')
CONTINENT_COLOUR = {c: K.COL[_CONT[i]] for c, i in _ISO.items()}
_f = lambda lat, lon, k, cx=300, line=1.4: dict(lat=lat, lon=lon, k=k, cx=cx, line=line)
FRAMING = dict(
    united_states=_f(37.3, -95.8, 2.22, 291), canada=_f(58, -96, 1.88, 286), mexico=_f(23.6, -102, 3.75, 284), costa_rica=_f(9.65, -84.25, 22, 288, 2.4),
    bahamas=_f(24.75, -76.7, 17, 290, 2.4), colombia=_f(4.1, -73, 4.4, 297), peru=_f(-9.2, -75, 3.95, 298), brazil=_f(-14.2, -53.5, 1.95, 293),
    united_kingdom=_f(54.3, -2.6, 8.3, 306), france=_f(46.7, 2.2, 7.9, 289), iceland=_f(64.95, -19, 20, 284), italy=_f(41.9, 12.5, 6.5, 293),
    spain=_f(39.9, -3.4, 8.9, 283), portugal=_f(39.55, -8, 14.2, 300), netherlands=_f(52.15, 5.4, 26, 291, 2.4), germany=_f(51.1, 10.4, 9.1, 296),
    greece=_f(38.4, 23.4, 10.6, 286), morocco=_f(28.65, -9.0, 5.05, 294), japan=_f(38.0, 137.2, 5.2, 294), australia=_f(-26.8, 134, 2.45, 286))
_SPECK = ('833', '234', '831', '832')
_rgb = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], np.float32) / 255
_MONTHS = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()


# ---- facts ----------------------------------------------------------------------
def tile_name(country): return country.replace('_', ' ').title()
def tile_cities(country):
    if country == 'australia': return [dict(name='Sydney', lat=-33.87, lon=151.21, country='AUS', state=None, first_year=None, years=[], nights=0, home=False)]      # just added, no date yet
    return [c for c in cities() if c['country'] == _ISO[country]]


_MONTH = {t['country'].lower().replace(' ', '_'): t['start'][1] for t in trips_2026()} | dict(portugal=12, bahamas=4, costa_rica=1)


def _latest(country): return max((y for c in tile_cities(country) for y in c['years'] if not c['home']), default=None)


def facts_line(country):
    n, y = len(tile_cities(country)), _latest(country)
    if not y: return '1 city' if n == 1 else f'{n} cities'
    return f"{n} {'city' if n == 1 else 'cities'} · " + (f'{_MONTHS[_MONTH[country] - 1]} {y}' if country in _MONTH else str(y))


# ---- the sea, and land you have not been to ------------------------------------------
SEA, FAR, SHELF, SHOAL, LAKE = '#0F3C78', '#13498F', '#13508F', '#1874B6', '#14579F'
SUNLIT = .60                                                 # how much of the lamp's light flat land gets on the ball, seen from above (linear light)


def slate():
    """0..1 RGB of unvisited land as it reads on the globe. The colour is the globe's own; change it there and every map follows."""
    import importlib
    LOOK = importlib.import_module('q_globe').LOOK; c = _rgb(LOOK['land']); lin = np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4) * SUNLIT
    return np.where(lin <= .0031308, lin * 12.92, 1.055 * lin ** (1 / 2.4) - .055).astype(np.float32)


def slate_land(f, sm, close=1.):
    """slate() with the globe's hills: the same lamp, upper left, a little stronger than on coloured land. f(name) samples the height map, sm(a, r) blurs.
    close: how much of the hills shows. Very close up the height map itself runs out of detail and turns blotchy, so hills() lowers it there."""
    h = sm(-f('ge') * .66 + f('gn') * .75, .7); h = h / (1e-3 + np.percentile(np.abs(h), 84)); t = np.exp(np.clip(.22 * close * sm(f('tex'), .7), -.18, .2))
    return np.clip(slate() * np.clip(t * (1 + np.clip(.105 * close * h, -.24, .30)), .70, 1.36)[..., None], 0, 1)
def hills(k): return float(np.interp(k, (18, 30), (1., .4)))      # k: points to a degree of latitude


def steps(spec, H, W, S=3):
    """The multiplied steps of near= / calm= as an H x W picture, or 1."""
    out = 1.
    for q in spec or ():
        if not isinstance(q, (tuple, list)): out = out * q; continue
        ax, a, b = q; v = (np.arange(W) + .5)[None] / S if ax == 'x' else (np.arange(H) + .5)[:, None] / S; t = np.clip((v - a) / (b - a), 0, 1); out = out * (t * t * (3 - 2 * t))
    return np.broadcast_to(np.asarray(out, np.float32), (H, W))


def sea_rgb(H, W):
    """A plain piece of the sea: one long change from edge to edge, with half a level of noise so that no step shows."""
    t = (np.arange(W) + .5) / W; t = (t * t * (3 - 2 * t))[None, :, None]
    return (_rgb(SEA) * (1 - t) + _rgb(FAR) * t + (np.random.default_rng(7).random((H, W, 1)) - .5) / 255).astype(np.float32)


def water(land, sm, calm=None, plain=None):
    """The sea with a paler shelf along every coast. plain: a flat colour instead of the long change (the inset box of one region)."""
    H, W = land.shape; t = ((np.clip(sm(land, 5) * 1.25, 0, 1) * .55 + np.clip(sm(land, 14) * 1.1, 0, 1) * .45) * steps(calm, H, W))[..., None]
    deep = sea_rgb(H, W) if plain is None else np.broadcast_to(np.asarray(plain, np.float32), (H, W, 3)); mid = _rgb(SHELF) if plain is None else deep * .55 + _rgb(SHOAL) * .45
    return np.where(t < .5, deep + (mid - deep) * t * 2, mid + (_rgb(SHOAL) - mid) * (t * 2 - 1))


# ---- the map ---------------------------------------------------------------------
def _kept(polys, been=(), small=.01):
    """The main land, islands of at least a hundredth of it, and any island you have been to."""
    P = sorted(polys, key=lambda p: -_area(p[0])); m = P[0][0]; q = np.cos(np.radians(m[:, 1].mean()))
    on = {min(range(len(P)), key=lambda n: np.hypot((P[n][0][:, 0] - b) * q, P[n][0][:, 1] - a).min()) for a, b in been}
    return [p for n, p in enumerate(P) if n == 0 or n in on or _area(p[0]) >= small * _area(m)]


def _own(country): return _kept(world()[_WID[_ISO[country]]], [(c['lat'], c['lon']) for c in tile_cities(country)])


@functools.lru_cache(None)
def _relief():
    """The globe's height map, memory-mapped so that only the part a tile shows is read."""
    from scenes import globe2 as g2
    names = ('tex', 'ge', 'gn'); fs = [_KEEP + f'relief_{n}.npy' for n in names]
    if not all(map(os.path.exists, fs)): fs = ['/home/user/v2/out/v9/tiles/' + f'relief_{n}.npy' for n in names]
    if not all(map(os.path.exists, fs)):
        T = g2._tex()
        for n, f in zip(names, fs): np.save(f + f'.{os.getpid()}.npy', np.asarray(T[n], np.float32)); os.replace(f + f'.{os.getpid()}.npy', f)
        del T
    return g2._sample, {n: np.load(f, mmap_mode='r') for n, f in zip(names, fs)}


# at 3x on the 1:10m coast, inlets narrower than 1.6 points are filled (at this size a fjord is only a knot of white line), and the white edge follows that shore
def _double(a): return ndi.zoom(a, 2, order=1, grid_mode=True, mode='nearest') > .5
def _half(a): return a.reshape(a.shape[0] // 2, 2, a.shape[1] // 2, 2).mean((1, 3)).astype(np.float32)
def _shut(a, r=.8):
    from scipy.ndimage import distance_transform_edt as edt
    b = np.pad(_double(a), 24, mode='edge'); b = edt(edt(~b) <= r * 6) > r * 6 - .5; hole, n = ndi.label(~b); size = np.bincount(hole.ravel()); size[0] = 1 << 30; b |= size[hole] < 1200      # and no pinholes, up to an estuary's half
    return np.maximum(a, _half(b[24:-24, 24:-24].astype(np.float32)))
def _edge(a, line):
    from scipy.ndimage import distance_transform_edt as edt
    return _half(np.clip(line * 3 - edt(~_double(a)) + 1, 0, 1))


def _draw(country, w, h, lat, lon, k, cx, cy, line, big=False, *, near=None, calm=None, bare=False, shut=False, own=None):
    """w x h points of map at 3x as a float RGB array, and the projection (lat, lon) -> points. near, calm: see the top. bare: the country itself in slate too,
    for a map whose parts are lit one by one. shut: fill narrow inlets. own(ring) -> bool: which of the country's pieces to draw."""
    S = 3; W, H = int(round(w * S)), int(round(h * S)); q = float(np.cos(np.radians(lat)))
    proj = lambda la, lo: (cx + (lo - lon) * q * k, cy - (la - lat) * k)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); lo = lon + ((xx + .5) / S - cx) / (q * k); la = np.clip(lat - ((yy + .5) / S - cy) / k, -89, 89)
    def path(polys):
        p = skia.Path(); p.setFillType(skia.PathFillType.kEvenOdd)
        for poly in polys:
            for r in poly:
                a, b = proj(r[:, 1], r[:, 0]); p.addPoly([skia.Point(float(u), float(v)) for u, v in zip(a, b)], True)
        return p
    def cover(paths, stroke=None):
        a = np.zeros((H, W, 4), np.uint8); f = skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(W, H, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType), a, W * 4); c = f.getCanvas(); c.scale(S, S)
        P = skia.Paint(AntiAlias=True, Color=0xFFFFFFFF)
        if stroke: P.setStyle(skia.Paint.kStroke_Style); P.setStrokeWidth(stroke); P.setStrokeJoin(skia.Paint.kRound_Join)
        for p in paths: c.drawPath(p, P)
        f.flushAndSubmit(); del f; return a[..., 3].astype(np.float32) / 255
    me = path([p for p in _own(country) if own is None or own(p[0])]); rest = []; box = (lo.min(), la.min(), lo.max(), la.max())
    for i, polys in world().items():
        if i == _WID[_ISO[country]] or i in _SPECK or not polys: continue
        by = [p for p in _kept(polys) if p[0][:, 0].max() > box[0] and p[0][:, 0].min() < box[2] and p[0][:, 1].max() > box[1] and p[0][:, 1].min() < box[3] and np.ptp(p[0][:, 0]) < 180]
        if by: rest.append(path(by))
    A, V = cover([me]), steps(near, H, W); R = cover(rest) * V; A = _shut(A) if shut else A; land = np.maximum(A, R); sm = lambda a, r: ndi.gaussian_filter(a, r * S, mode='nearest')
    sample, T = _relief(); f = lambda n: sample(T[n], la.ravel(), lo.ravel()).reshape(H, W)
    tex = np.exp(np.clip(.26 * sm(f('tex'), .7), -.20, .24)); hill = sm(-f('ge') * .66 + f('gn') * .75, .8); hill = hill / (1e-3 + np.std(hill[A > .5])) if (A > .5).any() else hill * 0
    m = tex * (1 + np.clip(.060 * hill, -.15, .16)); m = np.clip(m / (m[A > .5].mean() if (A > .5).any() else 1) * 1.015, .74, 1.26)
    img = water(land, sm, calm); ground = slate_land(f, sm, hills(k))
    # neighbours: land you have not been to, hardly lighter than the sea is dark, with a faint line along its borders
    img = img * (1 - R[..., None]) + ground * R[..., None]; e = (cover(rest, .7) * .20 * V)[..., None]; img = img * (1 - e) + _rgb('#C6D2D6') * e
    # the country: a soft shade under it, its colour with gentle hills, a white edge
    st = 1.5 if big else 1.0; sh = np.clip(ndi.shift(sm(A, 2.2 * st), (2.4 * S * st, 0), order=1, mode='nearest'), 0, 1)[..., None] * .36 * (1 - A[..., None]); img = img * (1 - sh) + _rgb('#04101F') * sh
    col = _rgb('#%06X' % (CONTINENT_COLOUR[country] & 0xFFFFFF)); d = np.clip(1 - m, 0, 1)[..., None]; u = np.clip(m - 1, 0, 1)[..., None]
    c = col * (1 - d * np.array([.58, .88, .98], np.float32)); c = c + (1 - c) * u * .50; c = ground if bare else c; img = img * (1 - A[..., None]) + np.clip(c, 0, 1) * A[..., None]
    e = ((_edge(A, line) if shut else cover([me], line)) * (1 - A))[..., None] * .97; img = img * (1 - e) + e
    return np.clip(img, 0, 1), proj


def _map(*a, **k): return _draw(*a, **k)                     # q_places_common puts its own in this place (one Canada, Alaska apart)
def _map_shut(*a, **k): return _draw(*a, shut=True, **k)      # for a large map: give it the 1:10m coast (MT.world = Q._fine_world)


def _look(): return SEA, FAR, SHELF, SHOAL, LAKE, SUNLIT, tuple(np.round(slate() * 255).astype(int).tolist())      # a new colour, here or on the globe, draws every map again
def _cached(key, make):
    f = CACHE + f"{key[0]}_{key[1]}_{hashlib.md5(repr((VERSION, *_look(), *key)).encode()).hexdigest()[:10]}.png"
    if not os.path.exists(f):
        a = (make() * 255 + .5).astype(np.uint8); g = f + f'.{os.getpid()}.png'; Image.fromarray(a).save(g); os.replace(g, f)
    return _load(f)


@functools.lru_cache(64)
def _load(f): return skia.Image.fromarray(np.ascontiguousarray(np.asarray(Image.open(f).convert('RGBA'))), skia.kRGBA_8888_ColorType)


def _lay(s, im, x, y, w, h, r, dim):
    p = K.rrect(x, y, w, h, r); s.c.save(); s.c.clipPath(p, True); s.c.drawImageRect(im, skia.Rect.MakeXYWH(x, y, w, h), skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(AntiAlias=True))
    if dim: s.c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), K.paint(K.T.rgba(K.GROUND, dim)))
    s.c.drawPath(p, K.paint(K.T.rgba(K.WHITE, .16 * (1 - dim)), stroke=1.4)); s.c.restore(); s.changed()


def _ramp(x, full, clear): t = np.clip((clear - x) / (clear - full), 0, 1); return t * t * (3 - 2 * t)


def tile(s, country, x, y, w, h, *, radius=None, dim=0.0):
    F = FRAMING[country]; r = radius if radius is not None else (K.RADIUS.card if h >= 60 else K.RADIUS.tile)
    if w / h > 2.6: z = h / 78; args = (F['lat'], F['lon'], F['k'] * z, w - (370 - F['cx']) * z, h / 2, F['line']); near = (('x', w - 180 * z, w - 96 * z),)      # the neighbours' land comes in behind the words
    else: z = min(w / 112, h / 78) * .92; args = (F['lat'], F['lon'], F['k'] * z, w / 2, h / 2, max(1.0, F['line'] * min(1, z + .2))); near = None
    _lay(s, _cached((country, f'{w:g}x{h:g}', args, near), lambda: _map(country, w, h, *args, near=near)[0]), x, y, w, h, r, dim)
    la0, lo0, k, cx, cy = args[:5]; q = float(np.cos(np.radians(la0))); return lambda la, lo: (x + cx + (lo - lo0) * q * k, y + cy - (la - la0) * k)      # for a pin on the bar or swatch


def tile_open(s, country, x, y, w, h, *, pins=True, box=None, near=None, shut=False):
    """near: by default the neighbours' land melts into the sea under the head, and over the 66 points at the box's left edge."""
    C = tile_cities(country); x0, y0, x1, y1 = box or (w * .5, 104, w - 18, h - 70); near = near or (('x', x0 - 8, x0 + 66), ('y', 40, 120))
    main = _own(country)[0][0]; lo0, la0 = main.min(0); lo1, la1 = main.max(0); sx, sy = max(2.5, (lo1 - lo0) * .35), max(2.5, (la1 - la0) * .35)
    P = [(c['lat'], c['lon']) for c in C if lo0 - sx < c['lon'] < lo1 + sx and la0 - sy < c['lat'] < la1 + sy]
    big = [p[0] for p in _own(country) if lo0 - sx < p[0][:, 0].mean() < lo1 + sx and la0 - sy < p[0][:, 1].mean() < la1 + sy]
    lo0, la0 = np.min([r.min(0) for r in big], 0); lo1, la1 = np.max([r.max(0) for r in big], 0); lat, lon = float(la0 + la1) / 2, float(lo0 + lo1) / 2; q = np.cos(np.radians(lat))
    k = float(min((x1 - x0) / ((lo1 - lo0) * q), (y1 - y0) / (la1 - la0))); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; args = tuple(round(v, 4) for v in (lat, lon, k, cx, cy, 3.4 if FRAMING[country]['line'] > 2.1 else 3.0))
    _lay(s, _cached((country, f'open{w:g}x{h:g}', args, near, shut), lambda: _map(country, w, h, *args, big=True, near=near, shut=shut)[0]), x, y, w, h, K.RADIUS.card, 0)
    proj = lambda la, lo: (x + cx + (lo - lon) * float(q) * k, y + cy - (la - lat) * k)
    if pins:
        for la, lo in sorted(P, reverse=True):
            u, v = proj(la, lo); z = 21 / (7.2 * 3.05 + 1.6); s.c.save(); s.c.translate(u, v); s.c.scale(z, z); _pin_big(s, 0, 0, r=7.2); s.c.restore()
        s.changed()
    return proj


# ---- the sticker and the whole bar -------------------------------------------------
@functools.lru_cache(None)
def _stamp():
    """Of the stickers' own drawing code: a changed sticker is drawn again here by itself, whatever changed in it."""
    d = '/home/user/v2/stickers9/'; return hashlib.md5(b''.join(open(d + f, 'rb').read() for f in sorted(os.listdir(d)) if f.endswith('.py'))).hexdigest()[:8]


@functools.lru_cache(None)
def _vinyl(country):
    d = '/home/user/v2/out/v9/tiles/'; f = d + f'st_{country}_{_stamp()}.png'
    if not os.path.exists(f):
        import vinyl
        a = np.zeros((1100, 1100, 4), np.uint8); surf = skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(1100, 1100, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType), a, 4400)      # 1100: the United Kingdom is 930 high at this width
        vinyl.draw(surf.getCanvas(), country, 550, 550, 700); surf.flushAndSubmit(); g = f + f'.{os.getpid()}.png'; surf.makeImageSnapshot().save(g, skia.kPNG); os.replace(g, f)
    a = np.asarray(Image.open(f).convert('RGBA')); ys, xs = np.nonzero(a[..., 3] > 200)
    return skia.Image.fromarray(np.ascontiguousarray(a), skia.kRGBA_8888_ColorType), (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)


def sticker(s, country, cx, cy, size):
    im, (x0, y0, x1, y1) = _vinyl(country); k = size / max(y1 - y0, x1 - x0); c = s.c; c.save(); c.translate(cx, cy); c.scale(k, k); c.translate(-(x0 + x1) / 2, -(y0 + y1) / 2)
    c.drawImage(im, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), skia.Paint(AntiAlias=True)); c.restore(); s.changed()


def tile_bar(s, country, y, facts=None, *, x=16, w=370, h=78, dim=0.0, chevron='down', tag=None):
    tile(s, country, x, y, w, h, dim=dim); a = K.T.rgba(K.WHITE, 1 - dim * .5); m = y + h / 2
    if dim: s.c.saveLayerAlpha(skia.Rect.MakeXYWH(x, y - 4, w, h + 8), int(255 * (1 - dim)))
    sticker(s, country, x + 48, m, 66)
    if dim: s.c.restore(); s.changed()
    K.put(s, tile_name(country), x + 94, m - 4, 'row', a); K.put(s, facts or facts_line(country), x + 94, m + 18, 'caption', a)
    if chevron:
        cx = x + w - 24; s.c.drawCircle(cx, m, 13, K.paint(K.T.rgba(K.INK, .72 * (1 - dim)))); s.changed(); K.icon(s, 'caret-right', cx, m + (.6 if chevron == 'down' else 0), 14, a, weight='bold', rotate=90 if chevron == 'down' else 0); s.changed()
