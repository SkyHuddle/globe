"""Shared chrome of the six build-out ideas: one globe, one sheet. Import it, do not edit it.

    import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
    from b_common import *            # also brings the kit: text, paint, rrect, T, nav, skia, np, ...

FUNCTIONS
  globe_screen(camera=None, dim=0.0, counts=(19, 23, 164), highlight=None, *, markers='pins')
      -> Screen `s`: the globe as on the map, teardrop markers, counts row. camera: a Globe dict (default CAMERA; HALF_CAMERA
      is the stepped-back globe for the half sheet). dim 0..1 darkens globe and markers, not the counts. counts=None leaves the row
      off. highlight: an ISO code ('MEX') lifts that country with its white edge and shadow. markers: 'pins' | 'groups' (numbered drops,
      none touching) | None. Globe renders are cached on disk.
      Afterwards s.globe is the Globe and at(s, lat, lon) -> (x, y, visible) in points.
  sheet(s, stop, title='Places', subtitle='Last trip: Peru', passport=True, plus=True, search=False)
      -> content rectangle (x0, y0, x1, y1) in points below the header. stop: 'rest' | 'half' | 'full'. subtitle=None is allowed.
      search=True draws the search field under the header and the content starts below it.
  wheel_button(s)                      the round clock-arrow button, top right under the counts
  passport_button(s, cx, cy, size)     the little booklet; size = its height in points
  plus_button(s, cx, cy, d=50, glass=False)   the round plus. glass=False: as on the sheet. glass=True: real dark glass, for a plus
                                       that floats over the globe
  save(s, path)                        status bar, home indicator, contrast report, PNG. Call it last, once.
  drop(s, x, y, n)                     one numbered drop, its tip on the place
  clip_sheet(s, stop)                  context manager: clips drawing to the inside of the sheet, for lists that run off the bottom

GEOMETRY, in points (402 x 874; x 3 for pixels)
  Sheet: x 8 to 394, bottom 866 at every stop. Top corners radius 36, bottom 54.
    stop    top   sheet rect            content rect (no search)    content rect (search=True)
    rest    762   (8, 762, 394, 866)    (28, 848, 374, 848) empty   -
    half    452   (8, 452, 394, 866)    (28, 546, 374, 866)         (28, 602, 374, 866)
    full    184   (8, 184, 394, 866)    (28, 278, 374, 866)         (28, 334, 374, 866)
  Text aligns to x 28 and 374; full-width bars and cards use x 16 to 386 (BAR_X, BAR_W). Home indicator at y 861.
  Header (top = the stop's top): title baseline top + 55, 28 pt; subtitle baseline top + 75, 15 pt; button row centre top + 52.
  Passport button: centre (288, top + 52), 36 x 50.   rest (288, 814)   half (288, 504)   full (288, 236)
  Plus button:     centre (350, top + 52), d 50.      rest (350, 814)   half (350, 504)   full (350, 236)
  Search field:    x 16 to 386, top + 94 to top + 138.
  Wheel button:    centre (364, 152), d 44.
  Counts row:      numbers baseline 98, words 118, centres x 85, 201, 317.
"""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
import os, contextlib
import numpy as np, skia
from scipy import ndimage as ndi
from kit import *
from kit import nav
from kit.icons import icon
import p4_00_cover as V
import c_navigation_common as _C
from scenes import globe4b as _g4
from scenes.globe4b import Globe, STATES, _rings
from scenes.globe2 import vec as _vec
from scenes.world_data import cities, COUNTRIES
from screens.r3_01_map import CAMERA as _CAM, NAMES, HEIGHT, marker
from screens import r4_01_grouping_far as _far

STOPS = dict(rest=762, half=452, full=184)
SHEET_X, SHEET_W, SHEET_BOTTOM = 8, 386, 866
BAR_X, BAR_W = 16, 370
WHEEL = (364, 152)
INK = 0xFF14110A
MONA = dict(width='normal')
CAMERA = dict(_CAM, roll_deg=38)                                   # the map's camera, turned 3.5 degrees so Athens and Berlin clear the wheel button
HALF_CAMERA = dict(cx=603, cy=138 * 3 + 510, radius=510, lat0=28, lon0=-46, roll_deg=8)


def _counts(s, values, y=98, step=116):
    for i, (n, word) in enumerate(zip(values, ('countries', 'states', 'cities'))):
        x = 201 + (i - 1) * step
        text(s, str(n), x, y, size=44, width='semiexpanded', weight='bold', tracking_em=-.025, align='center')
        text(s, word, x, y + 20, size=16, width='semiexpanded', weight='semibold', tracking_em=-.005, align='center')


def at(s, lat, lon):
    x, y, vis, _ = s.globe.project(lat, lon); return float(x) / 3, float(y) / 3, bool(vis)


def _r(n): return 5.2 if n == 1 else 10.5 if n < 10 else 12
def _up(n): return HEIGHT * .62 if n == 1 else _r(n) * 1.55


def _groups(pts, gap=8):
    """Merge neighbours until no two heads come close and no tip lands on another head. Each group is (x, y, n); its tip
    stands on a real visited city, the middle one unless another member keeps it clear of the neighbours."""
    G = [[p] for p in pts]; A = [p[:2] for p in pts]                       # members; the city each tip stands on
    def clash(a, n, b, m, wide=True):
        ha, hb = (a[0], a[1] - _up(n)), (b[0], b[1] - _up(m)); d = lambda p, q: np.hypot(p[0] - q[0], p[1] - q[1])
        return max(_r(n) + _r(m) + (gap if wide else 3) - d(ha, hb), _r(n) + 3 - d(ha, b), _r(m) + 3 - d(hb, a), 15 - d(a, b), 0)
    def home(g):                                                           # a small country keeps its shape in view: stand on its top edge
        y = [m[1] for m in g]; x = [m[0] for m in g]
        return min(g, key=lambda m: m[1])[:2] if max(np.ptp(x), np.ptp(y)) < 12 else _far.place(g)
    while True:
        C = [(clash(A[i], len(G[i]), A[j], len(G[j])), i, j) for i in range(len(G)) for j in range(i)]; bad = [c for c in C if c[0] > 0]
        if not bad: break
        _, i, j = max(bad)
        for k in (i, j):                                                   # first try to stand on another member
            free = [m[:2] for m in G[k] if not any(clash(m[:2], len(G[k]), A[o], len(G[o])) for o in range(len(G)) if o != k)]
            if free: x, y = _far.place(G[k]); A[k] = min(free, key=lambda m: np.hypot(m[0] - x, m[1] - y)); break
        else: G[j] += G.pop(i); A.pop(i); A[j] = home(G[j])
    return [(x, y, len(k)) for (x, y), k in zip(A, G)]


def drop(s, x, y, n):
    """A group: the same pointed drop as one place, big enough for its number, so the land under it stays in view."""
    r = 10.5 if n < 10 else 12; h = r * 1.55; c = s.c; a = 52                 # degrees off straight down where the sides leave the head
    def shape(q, e=0):
        R = r + e; p = skia.Path(); p.arcTo(skia.Rect.MakeXYWH(x - R, y - h - R, 2 * R, 2 * R), 90 + a, 360 - 2 * a, True); p.lineTo(x, y + e * 1.5); p.close(); return p
    c.drawPath(shape(0, .5).makeOffset(1.2, 2.2) if hasattr(skia.Path, 'makeOffset') else shape(0, .8), paint(T.BLACK, .38, blur=2.4))
    c.drawPath(shape(0, 1.2), paint(0xFF15120B)); c.drawPath(shape(0), paint(T.WHITE)); z = 13
    text(s, str(n), x, y - h + z * .355, size=z, weight='bold', color=0xFF15120B, align='center')


def _markers(s, how, skip=None):
    P = []
    for c in cities():
        if c['country'] == skip or (how == 'pins' and c['name'] not in NAMES): continue
        x, y, vis, z = s.globe.project(c['lat'], c['lon']); x /= 3; y /= 3
        if vis and z > .06 and -10 < x < 412 and 100 < y < 880: P.append((x, y, c['name']))
    if how == 'pins':
        for x, y, _ in sorted(P, key=lambda p: p[1]): marker(s, x, y, HEIGHT)
    else:
        for x, y, n in sorted(_groups(P), key=lambda k: k[1]): marker(s, x, y) if n == 1 else drop(s, x, y, n)
    s.changed()


def _render(g, isos):
    """g.render(isos, STATES), kept on disk: a globe takes gigabytes and half a minute, and everyone draws the same few."""
    import hashlib; d = '/home/user/v2/out/v5/globe_cache/'; os.makedirs(d, exist_ok=True)
    f = d + hashlib.sha1(repr((sorted(g._cam.items()), sorted(isos), sorted(g.shade.items()))).encode()).hexdigest()[:16] + '.npy'
    if os.path.exists(f): return np.load(f)
    a = np.asarray(g.render(isos, STATES)); q = f'{f}.{os.getpid()}.npy'; np.save(q, a); os.replace(q, f); _free(); return a


def _free():
    """Let go of the globe's working arrays: several agents share this machine's memory."""
    import gc
    for m in [m for n, m in list(sys.modules.items()) if n.startswith('scenes.globe')]:
        for h in [m] + [v for v in vars(m).values() if isinstance(v, type)]:
            for v in list(vars(h).values()):
                if hasattr(v, 'cache_clear'): v.cache_clear()
    gc.collect()


def _lift(s, iso, isos, scale=1.045, rise=3.0, drop=5.5):
    """r4_03_tap_country's lift, for any country: its shape grown a little, white edge, two shadows, its own markers on top."""
    g = s.globe; lit = _render(g, isos)
    big = [p for p in _rings(iso) if np.ptp(_vec(p[0][:, 1], p[0][:, 0]) @ g.r) * g.R > 24]
    path = g._path(big); x0, y0 = g._ground()['box'][:2]; path.offset(float(x0), float(y0)); b = path.getBounds()
    mx, my = b.centerX(), b.centerY(); M = skia.Matrix(); M.setScale(scale, scale, mx, my); M.postTranslate(0, -rise * 3); path.transform(M)

    def cover(width=None):
        a = np.zeros((2622, 1206), np.uint8); f = skia.Surface.MakeRasterDirect(skia.ImageInfo.MakeA8(1206, 2622), a, 1206); q = skia.Paint(AntiAlias=True)
        if width: q.setStyle(skia.Paint.kStroke_Style); q.setStrokeWidth(width); q.setStrokeJoin(skia.Paint.kRound_Join)
        f.getCanvas().drawPath(path, q); f.flushAndSubmit(); del f; return a.astype(np.float32) / 255
    m = cover(); line = cover(1.8 * 3); solid = np.maximum(m, line); img = s.snapshot()[..., :3].astype(np.float32) * .82
    far = ndi.shift(ndi.gaussian_filter(solid, 13), ((drop + 1.5) * 3, 3), order=1); near = ndi.shift(ndi.gaussian_filter(solid, 4.5), (drop * 3, 2), order=1)
    img *= ((1 - .50 * far) * (1 - .52 * near))[..., None]
    yy, xx = np.mgrid[0:2622, 0:1206].astype(np.float32); sy, sx = my + (yy + rise * 3 - my) / scale, mx + (xx - mx) / scale
    top = np.dstack([ndi.map_coordinates(lit[..., k].astype(np.float32), [sy, sx], order=1) for k in range(3)])
    lum = top.mean(-1, keepdims=True); top = np.clip(lum + (top - lum) * 1.06, 0, 255) * 1.04
    img = img * (1 - m[..., None]) + top * m[..., None]; img = img * (1 - line[..., None]) + 255 * line[..., None]
    s.blit(np.clip(img + .5, 0, 255).astype(np.uint8), 0, 0); Q = []
    for c in cities():
        if c['country'] == iso:
            x, y, vis, z = g.project(c['lat'], c['lon'])
            if vis: Q.append(((my + (y - my) * scale - rise * 3) / 3, (mx + (x - mx) * scale) / 3))
    for y, x in sorted(Q): marker(s, x, y)
    s.changed()


def globe_screen(camera=None, dim=0.0, counts=(19, 23, 164), highlight=None, *, markers='pins'):
    cls = Globe if not highlight else type('Lit', (Globe,), dict(shade=dict(_g4.SHADE, **({highlight: _g4.CONTINENT[_g4.CONT[highlight]]}))))
    g = cls(1206, 2622, **(camera or CAMERA)); g._cam = dict(camera or CAMERA); s = Screen(); s.globe = g; isos = [k for k, *_ in COUNTRIES]
    s.blit(_render(g, [k for k in isos if k != highlight]), 0, 0)
    if markers: _markers(s, markers, skip=highlight)
    if highlight: _lift(s, highlight, isos)
    if dim: s.changed(); s.blit((s.snapshot()[..., :3] * (1 - dim) + .5).astype(np.uint8), 0, 0); s.changed()
    if counts: _counts(s, counts)
    return s


def passport_button(s, cx, cy, size=50):
    """The booklet itself, small: cover art, spine, cream pages, and nothing a passport would not have."""
    c = s.c; h = size; w = h * .72; x, y = cx - w / 2, cy - h / 2; r = h * .085; u = h / 50; rad = (r * .45, r * .45, r, r)
    def leaf(dx, dy, e=0):
        q = skia.RRect(); rc = skia.Rect.MakeXYWH(x + dx + e, y + dy + e, w - 2 * e, h - 2 * e)
        q.setRectRadii(rc, [skia.Point(v, v) for v in (r * .4, r, r, r * .4)]); return skia.Path().addRRect(q)
    c.drawPath(leaf(1.2 * u, 4 * u), paint(T.BLACK, .50, blur=3.2 * u))
    c.drawPath(leaf(2.7 * u, 2.4 * u), paint(V.dark(V.COVER, .42))); c.drawPath(leaf(1.9 * u, 1.5 * u), paint(V.CREAM)); c.drawPath(leaf(1.0 * u, .7 * u), paint(V.dark(V.COVER, .30)))
    f = leaf(0, 0); c.drawPath(f, paint(V.COVER)); c.save(); c.clipPath(f, True)
    c.drawRect(skia.Rect.MakeXYWH(x, y, w * .10, h), paint(V.dark(V.COVER, .26))); c.restore()
    c.drawPath(leaf(0, 0, .4), paint(V.WHITE, .34, stroke=.8)); mx = x + w * .55; s.changed()
    V.globe4(s, mx, y + h * .60, w * .315, V.COVER, max(.9, .95 * u))
    n = measure('PASSPORT', size=10, width='expanded', weight='bold')          # the cover's own lettering, scaled with it: art, not a label
    text(s, 'PASSPORT', mx, y + h * .235, size=10 * w * .72 / n, width='expanded', weight='bold', align='center'); s.changed()


def plus_button(s, cx, cy, d=50, glass=False):
    if glass: nav.dark_glass(s, cx - d / 2, cy - d / 2, d, d)
    else: s.c.drawCircle(cx, cy, d / 2, paint(T.WHITE, .17)); s.changed()
    _C.plus(s, cx, cy, d * .192, d * .062)


def wheel_button(s):
    x, y = WHEEL; nav.dark_glass(s, x - 22, y - 22, 44, 44); icon(s, 'clock-counter-clockwise', x, y, 24, T.WHITE, weight='bold'); s.changed()


def sheet(s, stop, title='Places', subtitle='Last trip: Peru', passport=True, plus=True, search=False):
    top = STOPS[stop]; cy = top + 52
    if stop == 'full':                                                # a list you read: a calmer, denser body than at the lower stops
        nav.dark_glass(s, 8, top, 386, 866 - top, rt=36, rb=54, blur=30, tint=.80, shadow=.40); s.c.drawPath(capsule(201 - 29, top + 5, 58, 4), paint(T.WHITE, .38)); s.changed()
    else: nav.glass_sheet(s, top)
    text(s, title, 28, top + (55 if subtitle else 62), size=28, width='semiexpanded', weight='bold', tracking_em=-.012)
    if subtitle:
        nav._seen(s, 'sub', 28, top + 63, 150, 12, nav.SECOND); text(s, subtitle, 28, top + 75, size=15, weight='medium', color=nav.SECOND, **MONA)
    if passport: passport_button(s, 288 if plus else 354, cy, 50)
    if plus: plus_button(s, 350, cy, 50)
    y = top + 94
    if search:
        s.c.drawPath(rrect(16, y, 370, 44, 22), paint(T.WHITE, .13)); s.changed(); icon(s, 'magnifying-glass', 38, y + 22, 19, nav.SECOND, weight='bold')
        text(s, 'Search your places', 56, y + 28, size=17, weight='medium', color=nav.SECOND, **MONA); y += 56
    return (28, min(y, 848), 374, 848 if stop == 'rest' else SHEET_BOTTOM)


@contextlib.contextmanager
def clip_sheet(s, stop):
    top = STOPS[stop]; s.c.save(); s.c.clipPath(rrect(8, top, 386, 866 - top, 54), True)
    try: yield
    finally: s.c.restore(); s.changed()


def save(s, path):
    nav.report(); status_bar(s); home_indicator(s); os.makedirs(os.path.dirname(path), exist_ok=True); r = s.save(path); print(path); return r


if __name__ == '__main__':
    D = '/home/user/v2/out/v5/one-sheet/test-'
    s = globe_screen(); wheel_button(s); print(sheet(s, 'rest')); save(s, D + 'rest.png')
    s = globe_screen(HALF_CAMERA, markers='groups'); wheel_button(s); print(sheet(s, 'half', subtitle='Latest first')); save(s, D + 'half.png')
    s = globe_screen(dim=.3); print(sheet(s, 'full', search=True)); save(s, D + 'full.png')
