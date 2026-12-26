"""Places tab, BEST round. What every Places screen shares: tiles without an arrow, the land grown into the freed space, bars 88 high.
Built on y_places_common (the final v7 pass); nothing of v7 is changed. Cached pictures go to out/v9/places-tab/tiles/.

IMPORTING THIS MODULE CHANGES THE MAP TILES EVERYWHERE IN THE PROCESS (m_tiles itself is not edited), whatever name a script calls them by:
  one teardrop    pin(s, x, y, h), pin_big and tile_open's own pins all draw the globe's marker (q_globe._stand: hairline edge, sharp tip, soft shadow).
                  h is the whole height, tip to crown. 18 on any map of a country (as on the globe), 13 on a row's small map, 24 and up where one place
                  is the subject (24 one city in a card, 34 the city sheet, 36 home in Settings).
  one Canada      tile, tile_open, map_tile and _map draw Canada in the conic projection of places-tab/02, and give back the matching project().
  the States      Alaska and Hawaii are unlit land unless you have been there.
  finer coasts    an opened country uses the 1:10m coast.
v9: ONE SEA, ONE SLATE. The colours live in m_tiles (SEA, FAR, SHOAL, slate()). No veil lies over a tile any more: the neighbours' land melts into the sea
before it reaches the words, and the sea under them is the same from tile to tile. sea_card() is a plain card of that sea. Words on it: white (7 to 1), quiet
ones white at 74% or more (4.9), red ones RED_ON_SEA. The round globe button, the city sheet and the swipe are in q_places_kit.py."""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
import os, functools
import q_globe as QG                                         # before the y_ modules, as its docstring asks; the marker is drawn there and only there, and unvisited land takes its colour from there
from y_places_common import *
import y_places_common as Y, w_places_open_common as WO
from passport.util import world
OUT = '/mnt/project-files/mockups/v9/places-tab/'; os.makedirs(OUT, exist_ok=True)
_old = MT.CACHE; MT._relief(); MT.CACHE = '/home/user/v2/out/v9/places-tab/tiles/'; os.makedirs(MT.CACHE, exist_ok=True)      # the height map stays where it is, new tiles go to v9


def _everywhere(new, *old):
    """Put `new` in the place of these functions in every module that already holds one of them, and in the ones imported later."""
    for m in list(sys.modules.values()):
        for k, v in list(getattr(m, '__dict__', {}).items()) if getattr(m, '__file__', '') and '/home/user/v2' in (getattr(m, '__file__', '') or '') else []:
            if any(v is o for o in old): setattr(m, k, new)


# ---- one teardrop -------------------------------------------------------------------------
def pin(s, x, y, h=18, a=1.):
    """One place: the globe's own marker, its tip at x, y and h high."""
    QG.marker(s, x, y, h)


def pin_big(s, x, y, r=7.5, fill=WHITE, dot=None):
    """The old name and arguments (r = the head's radius) with the globe's drawing. A scaled canvas is undone first, so that the edge stays a hairline."""
    c = s.c; z = c.getTotalMatrix().getScaleX() / 3; c.save(); c.translate(x, y); c.scale(1 / z, 1 / z); r *= z; QG._stand(s, 0, 0, r)
    if fill != WHITE: c.drawPath(QG._tear(0, 0, r), paint(fill))
    c.drawCircle(0, -r * 2.28, r * .40, paint(0xFF14161B if dot is None else dot)); c.restore(); s.changed()


import w_places_list_common as _WL
from screens import r2_04_zoom_country as _R2
_everywhere(pin, WO.pin, _WL.pin); _everywhere(pin_big, _R2.pin_big, MT._pin_big)


# ---- the ground: near-black, with a quiet navy light behind the title and the search field ---------------------------------
SKY, SKY_AT = (0x132C55, 0x11274A, 0x0E1C34, 0x0B121E, GROUND & 0xFFFFFF), (0, .22, .52, .80, 1.)      # the Map's own sky and the Passport's navy, much weaker; from the light outwards
SKY_BOX = (201, 60, 470, 330)                                # its centre and half-axes: gone at y 390, so that the tiles below stand on the ground they always had
@functools.lru_cache(4)
def ground_pixels(w=1206, h=2622):
    from scipy.interpolate import PchipInterpolator
    cx, cy, a, b = SKY_BOX; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); k = 402 / w; t = np.hypot(((xx + .5) * k - cx) / a, ((yy + .5) * k - cy) / b)
    c = np.array([[v >> 16 & 255, v >> 8 & 255, v & 255] for v in SKY], np.float32); g = PchipInterpolator(SKY_AT, c)(np.clip(t, 0, 1)); r = np.random.default_rng(5); n = r.random((h, w, 1)) + r.random((h, w, 1)) - 1
    return np.where((t < 1)[..., None], np.clip(g + .5 + n * .9, 0, 255), c[-1]).astype(np.uint8)      # with a little noise, so that no step shows


def places_ground(s): H, W_ = s.snapshot().shape[:2]; s.changed(); s.blit(ground_pixels(W_, H)); s.changed()


def under_header(s, solid=104, end=122):
    """What has scrolled up is gone behind the compact header: the page's own ground again down to `solid`, then clear at `end`."""
    c = s.c; g = ground_pixels(); im = skia.Image.fromarray(np.ascontiguousarray(np.dstack([g, np.full(g.shape[:2], 255, np.uint8)])), skia.kRGBA_8888_ColorType); r = skia.Rect.MakeWH(402, end)
    c.save(); c.clipRect(r); c.saveLayer(r, None); c.drawImageRect(im, skia.Rect.MakeWH(402, 874), skia.SamplingOptions(skia.FilterMode.kLinear)); c.drawRect(r, paint(shader=linear(0, solid, 0, end, [WHITE, T.rgba(WHITE, 0)]), blend=skia.BlendMode.kDstIn)); c.restore(); c.restore(); s.changed()


import u_kit as _K
_everywhere(places_ground, _K.ground)                        # every Places screen calls ground(s), first launch's and the photos' too; the Map, the Passport and Settings bring their own


# ---- one Canada, the 48 states, and a finer coast where a country is opened ---------------------------------
@functools.lru_cache(None)
def _fine_world():
    from passport.util import topo, ROOT
    big = topo(f'{ROOT}/node_modules/world-atlas/countries-10m.json', 'countries'); return {i: big.get(i, p) for i, p in world().items()}


def _far(r): return r[:, 0].min() < -126 or r[:, 0].max() > 0 or r[:, 1].max() < 24        # Alaska with its panhandle, the Aleutians, Hawaii
_was = dict(own=MT._own, map=MT._map, open=MT.tile_open, tile=MT.tile)      # in a dict, where _everywhere() does not reach them
_AK = any(q.get('state') in ('AK', 'HI') for q in MT.tile_cities('united_states'))
def _own(country): P = _was['own'](country); return P if country != 'united_states' or _AK else [p for p in P if not _far(p[0])]


def _map(country, w, h, lat, lon, k, cx, cy, line, big=False, **kw):
    if country == 'canada': import q_places_regions as R; return R.canada_map(w, h, lat, lon, k, cx, cy, line, near=kw.get('near'))
    if country != 'united_states' or _AK: return _was['map'](country, w, h, lat, lon, k, cx, cy, line, big, **kw)
    now = MT.world; W0 = dict(now()); W0['unlit'] = [p for p in W0['840'] if _far(p[0])]; MT.world = lambda: W0      # land like any other you have not been to
    try: return _was['map'](country, w, h, lat, lon, k, cx, cy, line, big, **kw)
    finally: MT.world = now


def tile(s, country, x, y, w, h, *, radius=None, dim=0.0):
    if country == 'canada': import q_places_regions as R; return R.canada_tile(s, x, y, w, h, radius, dim)
    return _was['tile'](s, country, x, y, w, h, radius=radius, dim=dim)


def tile_open(s, country, x, y, w, h, *, pins=True, box=None, near=None):
    if country == 'canada': import q_places_regions as R; return R.canada_open(s, x, y, w, h, pins, box, near)
    now = MT.world; MT.world = _fine_world
    try: pr = _was['open'](s, country, x, y, w, h, pins=False, box=box, near=near, shut=True)
    finally: MT.world = now
    if pins:
        for u, v in sorted((pr(q['lat'], q['lon']) for q in tile_cities(country)), key=lambda t: t[1]): pin(s, u, v)
    return pr


_shut, _edge = MT._shut, MT._edge                            # inlets too narrow to draw are filled on the 1:10m coast, and the white edge follows that shore
MT._own, MT._map = _own, _map; _everywhere(tile, _was['tile']); _everywhere(tile_open, _was['open'])

# ---- the stickers: a folded corner means "this one has a photo" and nothing else ---------------------------------
HOLDS = set()                                                # which countries' stickers show the fold: Portugal, in the sample data; empty before the first photo
_drawn = MT._vinyl
@functools.lru_cache(None)
def _flat(f):
    from PIL import Image
    a = np.asarray(Image.open(f).convert('RGBA')); ys, xs = np.nonzero(a[..., 3] > 200); return skia.Image.fromarray(np.ascontiguousarray(a), skia.kRGBA_8888_ColorType), (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
def _vinyl(country):
    if country in HOLDS: return _flat(f'/home/user/v2/out/v9/passport/fold_{country}.png')
    return _drawn(country)
MT._vinyl = _vinyl
BAR_H, GAP = 88, 8                                           # a tile, and the air under it
SX, TX = 52, 104                                             # sticker centre and where the words start, from the tile's left
NAVY = MT._rgb(MT.SEA)                                       # the old name: what a map sinks into under words is its own sea


def _dark(col=None, land=.40):
    """Land you have not been to, inside a country you have. It was a dark tint of the continent's colour (maroon, aubergine); it is the globe's slate now, whatever is asked."""
    return MT.slate()


def hexa(c): r = (np.clip(c, 0, 1) * 255 + .5).astype(int); return 0xFF000000 | int(r[0]) << 16 | int(r[1]) << 8 | int(r[2])


# ---- how a country sits in its tile ------------------------------------------------------
SKIP = dict(france=lambda r: r[:, 0].max() < -8 or r[:, 1].max() < 40)
MOST = dict(brazil=106, mexico=126, canada=124, iceland=122, japan=96, australia=112, bahamas=104)
def framing(country, h=BAR_H, w=W, words=None):
    """The whole outline inside the tile, as large as the words allow: 5 clear above and below, 12 at the right."""
    R = [p[0] for p in MT._own(country) if not SKIP.get(country, lambda r: False)(p[0])]
    lo0, la0 = np.min([r.min(0) for r in R], 0); lo1, la1 = np.max([r.max(0) for r in R], 0); lat, lon = float(la0 + la1) / 2, float(lo0 + lo1) / 2; q = float(np.cos(np.radians(lat)))
    left = TX + (words if words is not None else max(wide(tile_name(country), 'row'), 118)) + 12; right = w - 13
    k = min((h - 11) / (la1 - la0), min(right - left, MOST.get(country, 112) * h / 88) / ((lo1 - lo0) * q)); span = (lo1 - lo0) * q * k
    cx = right - span / 2 if span > 84 else min(right - span / 2, max(left + span / 2, right - 46))
    return lat, lon, k, cx, span


@functools.lru_cache(None)
def room(country):
    """One width of words per country, the longest its tile can have, so that the land never jumps when a city or a date is added."""
    return max(wide(tile_name(country), 'row'), wide('00 cities · May 2026', 'caption'), wide(HOME_FACTS, 'caption') + 17 if country == 'united_states' else 0)


MELT = dict(peru=40, brazil=40, netherlands=34)             # over how many points before the country the neighbours' land comes in; short here, so that the Galápagos are no crumb in the sea, and England does not lie under "Netherlands"
def coming(country, clear):
    """near= for a closed tile: no land under the words, all of it where the country begins."""
    return ('x', round(max(clear - MELT.get(country, 84), TX + 40), 2), round(clear + 10, 2)),


def map_tile(s, country, y, h=BAR_H, x=X, w=W, words=None, line=None):
    if h == BAR_H: words = max(words or 0, room(country))
    if country == 'canada': import q_places_regions as R; return R.canada_bar(s, y, h, x, w, words, line)
    la, lo, k, cx, span = framing(country, h, w, words); near = coming(country, cx - span / 2 - 1); line = line or max(1.6, MT.FRAMING[country]['line'])
    MT._lay(s, MT._cached((country, f'q{w:g}x{h:g}', (round(la, 4), round(lo, 4), round(k, 4), round(cx, 2)), near, line), lambda: MT._map(country, w, h, la, lo, k, cx, h / 2, line, near=near)[0]), x, y, w, h, RADIUS.card, 0)


def sea_card(s, y, h=900, x=X, w=W, r=None):
    """A card that is plain sea, the same as in a tile: the ground of an opened country, or of a card on the Map."""
    s.c.drawPath(rrect(x, y, w, h, RADIUS.card if r is None else r), Y.sea_paint(x, w)); s.changed()


def bar_words(s, country, y, facts, home=False, h=BAR_H):
    m = y + h / 2; sticker(s, country, X + SX, m, 74); put(s, tile_name(country), X + TX, m - 4.5, 'row'); x = X + TX
    if home: icon(s, 'house', x + 5.7, m + 12.9, 15, WHITE, weight='fill'); s.changed(); x += 17
    put(s, facts, x, m + 18.5, 'caption')


def bar(s, country, y, facts=None, **_):
    """A closed tile. No arrow: the whole tile opens."""
    home = country == 'united_states' and not facts; facts = HOME_FACTS if home else facts or facts_line(country)
    map_tile(s, country, y, words=max(wide(tile_name(country), 'row'), wide(facts, 'caption') + (17 if home else 0))); bar_words(s, country, y, facts, home)


def together(P, h, clear=6):
    """Which markers of height h can stand by themselves: two that would leave less than `clear` points between them (head to head, or a tip to the other's head)
    become one. Returns lists of (x, y), the lowest last: that is where the shared marker stands."""
    r = h / 3.28; up = r * 2.28; d = lambda a, b: float(np.hypot(a[0] - b[0], a[1] - b[1]))
    near = lambda a, b: min(d(a, b) - 2 * r, d(a, (b[0], b[1] - up)) - r, d(b, (a[0], a[1] - up)) - r) < clear
    G = []
    for p in sorted(P, key=lambda t: t[1]):
        hit = [g for g in G if any(near(p, q) for q in g)]; G = [g for g in G if g not in hit] + [sorted([p] + [q for g in hit for q in g], key=lambda t: t[1])]
    return G


def stand(s, P, h=18):
    """The globe's own markers on a country's map; those too close to tell apart share one with their number, as on the globe."""
    for g in sorted(together(P, h), key=lambda g: g[-1][1]): u, v = g[-1]; pin(s, u, v, h) if len(g) == 1 else QG.drop(s, u, v, len(g))


ARROW = RIGHT - 30                                           # the arrow's centre: a 36 disc, 12 from the card's edge; the dots 46 to its left, so two whole touch areas
def dim(s, a=.60): s.c.drawRect(skia.Rect.MakeWH(402, 874), paint(T.rgba(GROUND, a))); s.changed()       # one strength behind every menu, strip and sheet
MORE = (ARROW - 46, BAR_H / 2)
def head(s, country, y, facts, more=False):
    """An opened country keeps its tile's sticker, name and facts, point for point. Only here is there an arrow, and it closes."""
    bar_words(s, country, y, facts); _d(s, ARROW, y + MORE[1], 'caret-right', -90, -.6); _d(s, MORE[0], y + MORE[1], 'dots-three', lit=more)


def _d(s, cx, cy, ic, turn=0, dy=0, lit=False):
    s.c.drawCircle(cx, cy, 18, paint(WHITE if lit else T.rgba(WHITE, .16))); s.changed(); icon(s, ic, cx, cy + dy, 17 if ic == 'caret-right' else 22, INK if lit else WHITE, weight='bold', rotate=turn); s.changed()


WO.MUTED = hexa(MT.slate())
