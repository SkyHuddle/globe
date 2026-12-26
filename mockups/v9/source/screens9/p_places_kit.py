"""Polish test (before-and-after), Places. Two switches over the app's own drawing code; no older file is changed.
  use(sea=False)   change 1 only: land you have not been to is the globe's slate, with its hills (map tiles, regions, the 48 states)
  use(sea=True)    changes 1 + 2: one bright sea, the globe's own (#0F3C78), from edge to edge. No dark veil over a tile any more: instead the
                   neighbours' land melts into the sea before it reaches the words, so nothing under the words is ever darker or lighter.
Pictures go to out/v9t/places/, tiles to /tmp/places/."""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
import hashlib, inspect
from q_places_open_common import *
import q_places_open_common as O, q_places_common as Q, q_places_regions as R, y_places_common as Y, w_places_open_common as WO, m_tiles as MT
OUT = '/home/user/v2/out/v9t/places/'; os.makedirs(OUT, exist_ok=True)
_old = MT.CACHE; MT.CACHE = '/tmp/places/tiles-%s/' % hashlib.md5(open(__file__, 'rb').read()).hexdigest()[:8]; os.makedirs(MT.CACHE, exist_ok=True)
for _f in os.listdir(_old):
    if _f.startswith('st_') and not os.path.exists(MT.CACHE + _f): os.symlink(_old + _f, MT.CACHE + _f)

SLATE, SEA, SHOAL = '#4C5F70', '#0F3C78', '#1670B0'         # unvisited land as it reads on the globe; the globe's own sea and shore (q_globe.LOOK)
OLD3 = ('#10407F', '#14579F', '#1676B8'); NEW3 = (SEA, '#13508F', '#1874B6')
MT._SEA3, MT._VEIL, MT._CALM, MT._ALL, MT._HILL, MT._FAR = OLD3, None, None, False, 1., False
STEP = .74                                                   # beside an opened country with regions, other countries let the sea through a little, so that its own slate reads first
FAR = '#13498F'
WATER = 0xFF0F3C78
MELT = dict(peru=40, brazil=40)                              # how far from the country the neighbours' land begins to melt; short here, so that the Galápagos are no crumb in the sea


def _slate(f, sm):
    """Slate with the globe's hills: the same lamp, upper left, a little stronger than on coloured land."""
    h = sm(-f('ge') * .66 + f('gn') * .75, .7); h = h / (1e-3 + np.percentile(np.abs(h), 84)); t = np.exp(np.clip(.22 * MT._HILL * sm(f('tex'), .7), -.18, .2))
    return np.clip(MT._rgb(SLATE) * np.clip(t * (1 + np.clip(.105 * MT._HILL * h, -.24, .30)), .70, 1.36)[..., None], 0, 1)
def _grid(fn, H, W):
    if fn is None: return 1.
    return np.broadcast_to(np.asarray(fn((np.arange(W) + .5)[None] / 3, (np.arange(H) + .5)[:, None] / 3), np.float32), (H, W))
def _long(deep, W, H):
    """One sea with one long change across a tile: the globe's own blue at the left, a little lighter at the right."""
    if MT._SEA3 is OLD3: return deep
    t = (np.arange(W) + .5) / W; t = (t * t * (3 - 2 * t))[None, :, None]; return (deep * (1 - t) + MT._rgb(FAR) * t + (np.random.default_rng(7).random((H, W, 1)) - .5) / 255).astype(np.float32)      # half a level of noise, so that no step shows
MT._slate, MT._grid, MT._long = _slate, _grid, _long


def sub(src, *pairs):
    for a, b in pairs: assert a in src, a; src = src.replace(a, b)
    return src


# ---- a country's tile: m_tiles._map with three words changed
_src = sub(inspect.getsource(Q._was['map']),
           ('land = np.maximum(A, R)', 'V = _grid(_VEIL, H, W); R = R * V; land = np.maximum(A, R)'),
           ("[..., None]\n    deep, mid, shoal = _rgb('#10407F'), _rgb('#14579F'), _rgb('#1676B8')", "[..., None]; t = t * np.asarray(_grid(_CALM, H, W))[..., None] if _CALM else t\n    deep, mid, shoal = map(_rgb, _SEA3); deep = _long(deep, W, H)"),
           ("_rgb('#41585C') * R[..., None]; e = (cover(rest, .7) * .20)", "_slate(f, sm) * R[..., None]; e = (cover(rest, .7) * .20 * V)"),
           ("img = img * (1 - A[..., None]) + np.clip(c, 0, 1) * A[..., None]", "c = _slate(f, sm) if _ALL else c; img = img * (1 - A[..., None]) + np.clip(c, 0, 1) * A[..., None]"))
exec(_src.replace('def _map(', 'def _map_new('), MT.__dict__)
exec(sub(_src, ('def _map(', 'def _map_shut('), ('A, R = cover([me]),', 'A, R = _shut(cover([me])),'), ('cover([me], line)', '_edge(A, line)')), MT.__dict__)
Q._was['map'] = MT._map_new
# ---- any country with regions
exec(sub(inspect.getsource(R.surface),
         ('land = np.maximum(A, N)', 'V = MT._grid(MT._VEIL, H_, W_); N = N * V; land = np.maximum(A, N)'),
         ("[..., None]; deep, mid, shoal = map(MT._rgb, ('#10407F', '#14579F', '#1676B8'))", "[..., None]; t = t * np.asarray(MT._grid(MT._CALM, H_, W_))[..., None] if MT._CALM else t; deep, mid, shoal = map(MT._rgb, MT._SEA3); deep = MT._long(deep, W_, H_) if whole or MT._FAR else deep; slate = MT._slate(f, sm)"),
         ("img = mix(img, MT._rgb('#3A5158'), N)", "img = mix(img, slate, N * %g)" % STEP), ('cover(near, .7) * .18', 'cover(near, .7) * .20 * V'),
         ('img = mix(img, lit(dark, .75), A)', 'img = mix(img, slate, A)')).replace('def surface(', 'def surface_new('), R.__dict__)
R.surface = R.surface_new
# ---- the 48 states: an unvisited one is cut out of a second picture, the same map all in slate

def _slate_states(w, h, lat, lon, k, cx, cy):
    def make():
        MT._ALL = True
        try: return MT._map('united_states', w, h, lat, lon, k, cx, cy, .01, big=True)[0]
        finally: MT._ALL = False
    return MT._cached(('united_states', 'all-slate', (w, h, lat, lon, k, cx, cy)), make)
WO._slate_states = _slate_states
exec(sub(inspect.getsource(WO.us_surface),
         ('c.drawPath(q_, paint(MUTED)); c.drawPath(q_, paint(MUTED, stroke=.8))', 'c.drawPath(q_, sp); sp.setStyle(skia.Paint.kStroke_Style); sp.setStrokeWidth(.8); c.drawPath(q_, sp); sp.setStyle(skia.Paint.kFill_Style)'),
         ("    for f, q_ in P.items():\n        if f not in seen", "    m_ = skia.Matrix(); m_.setScale(1 / 3, 1 / 3); m_.postTranslate(x, y); sp = skia.Paint(AntiAlias=True, Shader=_slate_states(w, h, lat, lon, k, cx, cy).makeShader(skia.TileMode.kClamp, skia.TileMode.kClamp, skia.SamplingOptions(skia.FilterMode.kLinear), m_))\n    for f, q_ in P.items():\n        if f not in seen")), WO.__dict__)
O.us_surface = us_surface = WO.us_surface
O.MUTED = WO.MUTED = Q.WO.MUTED = 0xFF000000 | int(SLATE[1:], 16)

_navy = Y.NAVY_CARD
_dir = MT.CACHE
def use(sea=True):
    """Set the sea for everything drawn after this call."""
    MT._SEA3 = NEW3 if sea else OLD3; MT.CACHE = _dir + ('sea/' if sea else 'old/'); os.makedirs(MT.CACHE, exist_ok=True)
    for f in os.listdir(_dir):
        if f.startswith('st_') and not os.path.exists(MT.CACHE + f): os.symlink(_old + f, MT.CACHE + f)
    for m in list(sys.modules.values()):
        if '/home/user/v2' in (getattr(m, '__file__', '') or '') and hasattr(m, 'NAVY_CARD'): m.NAVY_CARD = WATER if sea else _navy
    globals()['NAVY_CARD'] = WATER if sea else _navy
    O.LIFT = '#1F5496' if sea else '#143463'


class veil:
    """with veil(neighbours=f, shore=g): f and g are functions of (x, y) in points, 0..1: how much of the neighbours' land, and of the pale shore, shows."""
    def __init__(self, neighbours=None, shore=None): self.v = neighbours, shore
    def __enter__(self): self.o = MT._VEIL, MT._CALM; MT._VEIL, MT._CALM = self.v
    def __exit__(self, *a): MT._VEIL, MT._CALM = self.o
up = lambda v, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((v - a) / (b - a), 0, 1))      # 0 at a, 1 at b


# ---- the closed tile on the bright sea ------------------------------------------------------
def map_tile(s, country, y, h=BAR_H, x=X, w=W, words=None, line=None, tx=TX):
    if h == BAR_H: words = max(words or 0, room(country))
    if country == 'canada':
        right = w - 13; span = min(104 * h / 88, right - (tx + (words or 118) + 12)); x0 = right - span; clear = x0
    else: la, lo, k, cx, span = framing(country, h, w, words + tx - TX if words else None); clear = cx - span / 2 - 1
    a, b = max(clear - MELT.get(country, 84), tx + 40), clear + 10
    with veil(lambda u, v: up(u, a, b)):
        if country == 'canada': pr, back, _ = R.fit('canada', (x0, 5, right, h - 5)); im = MT._cached(('canada', f'p{w:g}x{h:g}', (round(x0, 2),)), lambda: R.surface('canada', w, h, pr, back, (), None, whole=True, edge=line / 2 if line else .8))
        else: im = MT._cached((country, f'p{w:g}x{h:g}', (round(la, 4), round(lo, 4), round(k, 4), round(cx, 2))), lambda: MT._map(country, w, h, la, lo, k, cx, h / 2, line or max(1.6, MT.FRAMING[country]['line']))[0])
    MT._lay(s, im, x, y, w, h, RADIUS.card, 0)
_mt = Q.map_tile
def bright_tiles(): Q._everywhere(map_tile, _mt)


# ---- an opened country with its rows at the left -------------------------------------------------
def globe_button(s, cx, cy): round_button(s, 'globe-hemisphere-west', cx, cy)


def country_card(s, country, y, C, facts, more=False, pinh=18, box=None, show=True):
    H = BAR_H + (len(C) + 1) * ROW + 8; box = box or (X + 174 + 12, BAR_H + 12, W - 12, BAR_H + (len(tile_cities(country)) + 1) * ROW + 8 - 70); r0 = MT._ramp
    with veil(lambda u, v: up(u, 178, 252) * up(v, 40, 120)):
        MT._ramp = lambda v, a, b: np.zeros_like(v)              # m_tiles' two dark veils are off
        try: pr = Q.tile_open(s, country, X, y, W, H, pins=False, box=box)
        finally: MT._ramp = r0
    P = {q['name']: pr(q['lat'], q['lon']) for q in C}; stand(s, [(float(u), float(v)) for u, v in P.values()], pinh)
    head(s, country, y, facts, more); city_rows(s, C, TXT, y + BAR_H, X + 184)
    if show: globe_button(s, RIGHT - 12 - 22, y + H - 12 - 22)
    return y + H, y + BAR_H, P


def uk_page(C, up_=0, show=True):
    s = newscreen(); n = ORDER.index('united_kingdom'); Q.bar(s, ORDER[n - 1], Y0 - up_); y = Y0 - up_ + TILE_H + TILE_GAP
    b, py, P = country_card(s, 'united_kingdom', y, C, UK_FACTS.format(len(C)), pinh=16, show=show)
    Q.bar(s, ORDER[n + 1], b + TILE_GAP); Q.bar(s, ORDER[n + 2], b + 2 * TILE_GAP + TILE_H); return s, y, b, py, P


# ---- regions on the bright sea --------------------------------------------------------------------
def sea_card(s, y, h=900):
    """An opened card's ground: the same sea, the same long change, as in a tile."""
    a, b = np.array(MT._rgb(SEA)), np.array(MT._rgb(FAR)); t = np.linspace(0, 1, 17); q = t * t * (3 - 2 * t); p = paint(shader=linear(X, 0, X + W, 0, [hexa(a * (1 - v) + b * v) for v in q], list(map(float, t)))); p.setDither(True)
    s.c.drawPath(rrect(X, y, W, h, RADIUS.card), p); s.changed()


def region_page(s, country, y, box, h, been, facts, ends, key='', edge=1.1, bottom=None):
    c = s.c; card = rrect(X, y, W, bottom or 900, RADIUS.card); sea_card(s, y, bottom or 900); pr, back, k = R.fit(country, box); a, b = ends
    with veil(lambda u, v: up(v, 44, 104) * up(v, b, a), lambda u, v: up(v, b, a)):
        MT._FAR = True; im = MT._cached((country, f'ppage{key}{box}{ends}{edge}{h}', ()), lambda: R.surface(country, W, h, pr, back, been, None, edge=edge)); MT._FAR = False
    c.save(); c.clipPath(card, True); c.drawImageRect(im, skia.Rect.MakeXYWH(X, y, W, h), skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(AntiAlias=True)); c.drawPath(card, paint(WHITE, .16, stroke=1.4)); c.restore(); s.changed()
    head(s, country, y, facts); return lambda la, lo: tuple(float(v) + d for v, d in zip(pr(la, lo), (X, y)))


def soft_neighbours(old):
    """The same step for the raster under the 48 states."""
    def f(*a, **k):
        v = MT._VEIL; MT._VEIL = (lambda x, y: STEP * (v(x, y) if v else np.ones_like(x + y)))
        try: return old(*a, **k)
        finally: MT._VEIL = v
    return f
O.us_surface = us_surface = soft_neighbours(us_surface)


def us_top(s, y, h=300):
    lat, lon = 37.0, -95.8; k = round(float(334 / (57.8 * np.cos(np.radians(lat)))), 3)
    s.c.save(); s.c.clipRect(skia.Rect.MakeLTRB(X + 1, y, RIGHT - 1, y + h - 2))
    with veil(lambda u, v: up(v, 52, 112) * up(v, 236, 176), lambda u, v: up(v, h - 4, h - 50)): us_surface(s, X, y, W, h, lat, lon, k, 185, 173, 0, lambda i: i, 'all')
    s.c.restore()


# ---- sheets: today's screen beside the proposed one ---------------------------------------------------
def sheet(name, now, after):
    from PIL import Image
    A, B = Image.open('/mnt/project-files/mockups/v9/' + now).convert('RGB'), Image.open(OUT + after).convert('RGB'); assert A.size == B.size == (1206, 2622)
    g, top = 60, 60 + 54 + 46; w, h = 3 * g + 2 * 1206, top + 2622 + g; im = Image.new('RGB', (w, h), (0x0B, 0x0C, 0x0E)); im.paste(A, (g, top)); im.paste(B, (2 * g + 1206, top))
    a = np.dstack([np.asarray(im), np.full((h, w), 255, np.uint8)]).copy(order='C'); surf = skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(w, h, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType), a, w * 4)
    from kit.text import text_path
    c = surf.getCanvas(); c.scale(3, 3)
    for t, x in (('Now', g), ('Proposed', 2 * g + 1206)):
        p = skia.Path(text_path(t, **dict(TYPE['row'], size=18))); q = p.computeTightBounds(); p.offset(x / 3 - q.left(), (60 + 46) / 3); c.drawPath(p, paint(WHITE))
    surf.flushAndSubmit(); Image.fromarray(a[..., :3]).save(OUT + name); print(name, (w, h))
