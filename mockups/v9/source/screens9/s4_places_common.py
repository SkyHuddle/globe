"""STYLE 4, map tiles. Copy of t_places_tab_common.py with the bar redrawn as a strip of map."""
"""Shared by the Places tab screens (t_places_tab_1 to 5): the Country stack, full screen, under a "Places" title.
Adapted from b_country_stack_common.py. Chrome (tab bar, plus) comes from t_common.py and is drawn last by finish()."""
from t_common import *
import t_common as TC
import functools, unicodedata
from scipy import ndimage as ndi
from PIL import Image
from passport.util import font, ink_bounds, CONT, CAP, state_shape, fit_font, world, ISO as WID, _area, _norm
from scenes.world_data import trips_2026
from kit.text import measure
from kit.canvas import Screen
from screens.r2_04_zoom_country import pin_big

COL = dict(NA=0xFFFF6A5A, SA=0xFF34D17F, EU=0xFFFFC53D, AF=0xFFFF9A3D, AS=0xFF9B8CFF, OC=0xFFFF7AB8)
CNAME = dict(NA='North America', SA='South America', EU='Europe', AF='Africa', AS='Asia')
WHITE, GROUND, SECOND = 0xFFFFFFFF, 0xFF0B0C0E, nav.SECOND
OUT = '/mnt/project-files/mockups/v6/places-styles/'
CACHES = ('/home/user/v2/out/v5/country-stack/', '/home/user/v2/out/v4/places/')
NAME = {i: n for i, n, _ in COUNTRIES}
KEY = {i: n.lower().replace(' ', '_') for i, n, _ in COUNTRIES}
BY = {i: [c for c in cities() if c['country'] == i] for i in NAME}
MONTHS = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
# month of the latest visit where the sample data has one (trips_2026; passport/data.py for the 2025 three); the rest know only the year
MONTH = {next(i for i, n in NAME.items() if n == t['country']): t['start'][1] for t in trips_2026()} | dict(PRT=12, BHS=4, CRI=1)
TILT = dict(PER=-5, MAR=4, GBR=-4, BRA=5, MEX=-3, ISL=4, PRT=-4, BHS=5, CRI=-4, DEU=3, USA=-4, CAN=4, COL=-4)

# LAYOUT, points. A bar is 76 high (66 on the old full sheet, 88 on the old half sheet).
X, W, BH, GAP, R = 16, 370, 78, 4, 24
TX = 20                                   # the title's left edge; words inside an opened card start at 34
TOP = 201                                 # the first bar, list at rest
TOP2 = 120                                # the first bar, list scrolled: title, search and order in one row
CUT = 775                                 # where the bar the glass cuts through should start: colour and the sticker's head show, no half letters
GLASS = TC.BAR[1]                         # 791: the top of the tab bar's glass


def latest(i): return max(y for c in BY[i] for y in c['years'] if not c['home'])
def when(i): return f'{MONTHS[MONTH[i] - 1]} {latest(i)}' if i in MONTH else str(latest(i))
def ncity(n): return f'{n} city' if n == 1 else f'{n} cities'
def order(): return sorted(NAME, key=lambda i: (-latest(i), -MONTH.get(i, 0), NAME[i]))      # a year with no month goes to the end of that year


@functools.lru_cache(None)
def _st(key):
    f = next(d + f'st_{key}.png' for d in CACHES if os.path.exists(d + f'st_{key}.png'))
    a = np.asarray(Image.open(f).convert('RGBA')); ys, xs = np.nonzero(a[..., 3] > 200)
    return skia.Image.fromarray(np.ascontiguousarray(a), skia.kRGBA_8888_ColorType), (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)


def sticker(s, i, cx, cy, h, tilt=0, maxw=None):
    im, (x0, y0, x1, y1) = _st(KEY[i]); k = h / (y1 - y0)
    if maxw: k = min(k, maxw / (x1 - x0))
    c = s.c; c.save(); c.translate(cx, cy); c.rotate(tilt); c.scale(k, k); c.translate(-(x0 + x1) / 2, -(y0 + y1) / 2)
    c.drawImage(im, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), skia.Paint(AntiAlias=True)); c.restore(); s.changed()


def big(s, t, x, y, size, color=INK, wdth=112.5, wght=700):
    f = font(size, wdth, wght); b = ink_bounds(t, f); s.c.drawString(t, x - b.left(), y, f, paint(color)); return b.width()


def mid(s, t, x, y, size=15, color=INK, weight='medium', align='left', **k):
    return text(s, t, x, y, size=size, width='normal', weight=weight, color=color, align=align, **k)


# ---------------------------------------------------------------- MAP TILES (style 4)
from scenes import globe2 as g2
from scenes.globe4b import SHADE
CACHE_TILES = {}
# framing of a bar: centre lat, lon of the country, points per degree of latitude, where that centre sits in the bar (x, y in points)
FRAME = dict(PER=(-9.6, -75.0, 7.6, 300, .50), MAR=(31.6, -6.4, 12.2, 300, .50), GBR=(54.35, -2.9, 10.6, 339, .50), BRA=(-14.4, -52.4, 3.6, 300, .50),
             MEX=(23.2, -100.6, 5.5, 297, .50), ISL=(64.95, -18.8, 22.5, 303, .50), PRT=(39.6, -8.0, 20.5, 306, .50), BHS=(25.4, -76.8, 15.0, 305, .5),
             CRI=(9.8, -84.1, 26., 300, .5), DEU=(51.1, 10.3, 11.5, 300, .5), USA=(38.6, -96.5, 3.7, 290, .5), CAN=(56.5, -96., 3.0, 290, .5))
SPECK = ('833', '234', '831', '832')      # Isle of Man, Faroes, Channel Islands: left out like every other small island
_rgb = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], np.float32) / 255


def kept(polys, been=(), small=.01):
    """One rule for islands, the same on every tile: the main land, islands of at least a hundredth of it, and any island you have been to."""
    P = sorted(polys, key=lambda p: -_area(p[0])); m = P[0][0]; q = np.cos(np.radians(m[:, 1].mean()))
    on = {min(range(len(P)), key=lambda n: np.hypot((P[n][0][:, 0] - b) * q, P[n][0][:, 1] - a).min()) for a, b in been}
    return [p for n, p in enumerate(P) if n == 0 or n in on or _area(p[0]) >= small * _area(m)]


def map_tile(iso, w, h, la0, lo0, k, cx, cy, line=1.5, seat=1.0, hush=None, soft=1.0):
    """w x h points of map as an RGB array at 3x: the globe's ocean, muted neighbours, and one country in its colour with a white edge.
    Plate projection with the longitude squeezed by the cosine of the centre latitude; k = points per degree of latitude. Returns (array, project)."""
    key = (iso, w, h, la0, lo0, k, cx, cy)
    if key in CACHE_TILES: return CACHE_TILES[key]
    S = 3; W_, H_ = int(round(w * S)), int(round(h * S)); q = float(np.cos(np.radians(la0)))
    proj = lambda la, lo: (cx + (lo - lo0) * q * k, cy - (la - la0) * k)
    yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float32); lon = lo0 + ((xx + .5) / S - cx) / (q * k); lat = la0 - ((yy + .5) / S - cy) / k
    def path(polys):
        p = skia.Path(); p.setFillType(skia.PathFillType.kEvenOdd)
        for poly in polys:
            for r in poly:
                x, y = proj(r[:, 1], r[:, 0]); p.addPoly([skia.Point(float(u), float(v)) for u, v in zip(x, y)], True)
        return p
    def cover(paths, stroke=None):
        a = np.zeros((H_, W_, 4), np.uint8); f = skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(W_, H_, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType), a, W_ * 4); c = f.getCanvas(); c.scale(S, S)
        P = skia.Paint(AntiAlias=True, Color=WHITE)
        if stroke: P.setStyle(skia.Paint.kStroke_Style); P.setStrokeWidth(stroke); P.setStrokeJoin(skia.Paint.kRound_Join)
        for p in paths: c.drawPath(p, P)
        f.flushAndSubmit(); del f; return a[..., 3].astype(np.float32) / 255
    me = path(kept(world()[WID[iso]], [(c['lat'], c['lon']) for c in BY[iso]])); rest = []
    box = (lon.min(), lat.min(), lon.max(), lat.max())
    for i, polys in world().items():
        if i == WID[iso] or i in SPECK or not polys: continue
        near = [p for p in kept(polys) if p[0][:, 0].max() > box[0] and p[0][:, 0].min() < box[2] and p[0][:, 1].max() > box[1] and p[0][:, 1].min() < box[3] and np.ptp(p[0][:, 0]) < 180]
        if near: rest.append(path(near))
    A, R_ = cover([me]), cover(rest); quiet = 1.0 if hush is None else .22 + .78 * np.clip(((xx + .5) / S - hush) / 46, 0, 1)      # neighbours keep their voice down under the words
    R_ = R_ * quiet; land = np.maximum(A, R_); sm = lambda a, r: ndi.gaussian_filter(a, r * S, mode='nearest')
    # ground texture and hill light, the same source the globe uses
    T = g2._tex(); f = lambda n: g2._sample(T[n], lat.ravel(), lon.ravel()).reshape(H_, W_)
    tex = np.exp(np.clip(.30 * sm(f('tex'), .5), -.24, .28)); hill = sm(-f('ge') * .66 + f('gn') * .75, .5); hill = hill / (1e-3 + np.std(hill[land > .5]) if (land > .5).any() else 1)
    form = 1 + np.clip(.085 * hill, -.20, .22)
    # ocean: the globe's blue, a paler shelf along the coast, a little deeper to the open side
    shelf = np.clip(sm(land, 5) * 1.25, 0, 1) * .55 + np.clip(sm(land, 14) * 1.1, 0, 1) * .45; deep, mid_, shoal = _rgb('#134B92'), _rgb('#1763B0'), _rgb('#1486CC')
    t = shelf[..., None]; img = np.where(t < .5, deep + (mid_ - deep) * t * 2, mid_ + (shoal - mid_) * (t * 2 - 1))
    # neighbours: muted land with a thin light border, as the Map tab dims everything but the country you tapped
    r = _rgb('#5C6B66') * (tex ** 1.5 * form)[..., None]; img = img * (1 - R_[..., None]) + r * R_[..., None]
    e = (cover(rest, .7) * quiet * .42)[..., None]; img = img * (1 - e) + _rgb('#C6D2D6') * e
    # the country lifts off the water: soft shade below it, then colour, inner light at the upper edge, white border
    sh = np.clip(ndi.shift(sm(A, 2.2 * seat), (2.6 * S * seat, 0), order=1, mode='nearest'), 0, 1)[..., None] * .55; img = img * (1 - sh * (1 - A[..., None])) + _rgb('#04101F') * sh * (1 - A[..., None]) * .6
    col = _rgb('#%06X' % (COL[CONT[iso]] & 0xFFFFFF)); m = np.clip(tex * form, .60, 1.35); d = np.clip(1 - m, 0, 1)[..., None] * soft; u = np.clip(m - 1, 0, 1)[..., None] * soft
    c = col * (1 - d * np.array([.62, .95, 1.05], np.float32)); c = c + (1 - c) * u * .55                  # valleys go warmer and deeper, never grey; ridges go paler
    glow = np.clip(1 - sm(A, 3.2) * 1.0, 0, 1)[..., None] * A[..., None]; c = c + (1 - c) * glow * .34
    img = img * (1 - A[..., None]) + np.clip(c, 0, 1) * A[..., None]
    e = cover([me], line)[..., None] * .97; img = img * (1 - e) + e
    CACHE_TILES[key] = (np.clip(img, 0, 1), proj); return CACHE_TILES[key]


def shadeleft(img, x_full, x_clear, a=.62):
    """The dark gradient under the words: full to x_full, gone at x_clear (points)."""
    x = np.arange(img.shape[1]) / 3; t = np.clip((x_clear - x) / (x_clear - x_full), 0, 1); t = (t * t * (3 - 2 * t) * a)[None, :, None]
    return img * (1 - t) + _rgb('#071427') * t


def lay(s, img, x, y, r):
    a = np.dstack([(img * 255 + .5).astype(np.uint8), np.full(img.shape[:2], 255, np.uint8)]); h, w = a.shape[0] / 3, a.shape[1] / 3
    im = skia.Image.fromarray(np.ascontiguousarray(a), skia.kRGBA_8888_ColorType); p = rrect(x, y, w, h, r)
    s.c.save(); s.c.clipPath(p, True); s.c.drawImageRect(im, skia.Rect.MakeXYWH(x, y, w, h), skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(AntiAlias=True))
    s.c.drawPath(p, paint(WHITE, .20, stroke=1.6)); s.c.restore(); s.changed()                        # .8 pt of light just inside the edge


def bar(s, y, i, path=None):
    """One country as a strip of map: sticker, name, count and last visit on the dark end; the country itself on the other."""
    cy = y + BH / 2; x = 114; f = fit_font(NAME[i], 194, 25, 20, hi=112.5); b = ink_bounds(NAME[i], f); sub = f'{ncity(len(BY[i]))} · {when(i)}'
    end = max(x + b.width(), x + measure(sub, size=16, width='normal', weight='semibold') + 22) - X
    la, lo, k, fx, fy = FRAME[i]; img, _ = map_tile(i, W, BH, la, lo, k, fx, BH * fy, line=1.4, hush=end - 20)
    lay(s, shadeleft(img, end - 30, end + 44), X, y, R)
    s.c.drawString(NAME[i], x - b.left(), cy - 1, f, paint(WHITE)); s.changed(); mid(s, sub, x, cy + 21.5, 16, WHITE, weight='semibold')
    icon(s, 'caret-right', x + measure(sub, size=16, width='normal', weight='semibold') + 14, cy + 16.4, 13, WHITE, weight='bold', rotate=90); return cy   # the whole bar opens; the caret rides with the words so the map stays clear


def bar_sticker(s, y, i): sticker(s, i, 64, y + BH / 2, 80, TILT.get(i, 0), maxw=84)


def order_menu(s, y, label):
    """The one order control, dark glass, at the right margin. Returns its left edge."""
    mw = measure(label, size=16, width='normal', weight='semibold'); w = 16 + mw + 8 + 10 + 15; x = X + W - w
    nav.dark_glass(s, x, y, w, 44, shadow=0, tint=.70); nav._seen(s, label, x + 16, y + 16, mw, 13, WHITE)
    mid(s, label, x + 16, y + 27.7, 16, WHITE, 'semibold', optical=False); icon(s, 'caret-right', x + w - 20, y + 22.8, 12, WHITE, rotate=90); s.changed(); return x


def header(s, label):
    """At rest: the title, a quiet line, then search and order on one row."""
    big(s, 'Places', TX, 97, 34, WHITE); mid(s, f'{len(NAME)} countries · {len(cities())} cities', TX, 120, 16, SECOND); y = 140
    fw = order_menu(s, y, label) - 8 - X
    s.c.drawPath(rrect(X, y, fw, 44, 22), paint(T.WHITE, .13)); s.changed(); icon(s, 'magnifying-glass', 38, y + 22, 19, SECOND, weight='bold')
    text(s, 'Search your places', 56, y + 28, size=17, weight='medium', color=SECOND, **MONA)


def header_small(s, label):
    """Scrolled: the title shrinks to one row and search folds to a button, so an opened country gets the screen."""
    y = 60; big(s, 'Places', TX, y + 22 + 24 * CAP / 2, 24, WHITE); x = order_menu(s, y, label) - 8 - 44
    nav.dark_glass(s, x, y, 44, 44, shadow=0, tint=.70); icon(s, 'magnifying-glass', x + 22, y + 22, 20, WHITE, weight='bold'); s.changed()


def ground(): return Screen(bg=GROUND)


def fade(s, y0, y1, up=False, dark=1.0):
    """What runs off an edge of the list sinks into the ground: down from y0 to y1, or up (y1 clear, y0 gone)."""
    a = s.snapshot(); p, q = int(y0 * 3), int(y1 * 3); k = np.clip(np.arange(q - p) / (q - p), 0, 1)[:, None, None]
    if up: k = 1 - k
    k = k * k * (3 - 2 * k) * dark; g = np.array([(GROUND >> v) & 255 for v in (16, 8, 0)], np.float32)
    a[p:q, :, :3] = (a[p:q, :, :3] * (1 - k) + g * k + .5).astype(np.uint8); s.changed()


def under_bar(s, y0=GLASS - 5, y1=816, dark=1.0):
    """iOS's scroll edge: the list stays crisp down to the glass, then sinks into the ground behind the bar and the plus."""
    fade(s, y0, y1, dark=dark); a = s.snapshot(); Y = int(y1 * 3); g = np.array([(GROUND >> v) & 255 for v in (16, 8, 0)], np.float32)
    a[Y:, :, :3] = (a[Y:, :, :3] * (1 - dark) + g * dark + .5).astype(np.uint8); s.changed()


def finish(s, name, bar_=True):
    if bar_: under_bar(s); chrome(s, 1)
    save(s, OUT + name)


def close_button(s, y, col):
    """Collapse: a chevron-up in a small dark circle at an opened card's top right (36 across, 44 to touch)."""
    x, yy = X + W - 31, y + 31; s.c.drawCircle(x, yy, 18, paint(INK)); s.changed(); icon(s, 'caret-right', x, yy - .8, 16, col, weight='bold', rotate=-90)


def pin(s, x, y, h=19.):
    k = h / (7.2 * 3.05 + 1.6); s.c.save(); s.c.translate(x, y); s.c.scale(k, k); pin_big(s, 0, 0, r=7.2); s.c.restore()


def shape(rings, cx, cy, k):
    p = skia.Path()
    for r in rings: p.addPoly([skia.Point(cx + float(a) * k, cy + float(b) * k) for a, b in r], True)
    return p


def country(iso, places, small=.01):
    """A country's outline with one rule for its islands: the main land, every island at least a hundredth of its size, and
    any island you have been to. Smaller ones are left out everywhere, so nothing floats alone as a speck."""
    P = sorted((p[0] for p in world()[WID[iso]]), key=_area, reverse=True); m = P[0]; q = np.cos(np.radians(m[:, 1].mean())); lo, hi = m.min(0), m.max(0); span = max(hi - lo)
    far = lambda r: max(np.maximum(0, np.maximum(lo - r.mean(0), r.mean(0) - hi))) > .3 * span                                # overseas territories
    been = {min(range(len(P)), key=lambda n: np.hypot((P[n][:, 0] - b) * q, P[n][:, 1] - a).min()) for a, b, *_ in places}
    keep = [r for n, r in enumerate(P) if n == 0 or n in been or (_area(r) >= small * _area(m) and not far(r))]
    print(iso, 'rings kept', len(keep), 'of', len(P)); return _norm(keep, places)


def plain(t): return ''.join(k for k in unicodedata.normalize('NFD', t) if unicodedata.category(k) != 'Mn').lower()


def rule(s, x0, x1, y, a=.30): s.c.drawRect(skia.Rect.MakeLTRB(x0, y, x1, y + 2 / 3), paint(INK, a))
