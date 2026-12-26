"""Style 1, tinted glass (see STYLES.md). Copied from t_places_tab_common.py. Shared by the Places tab screens: the Country stack, full screen, under a "Places" title.
Adapted from b_country_stack_common.py. Chrome (tab bar, plus) comes from t_common.py and is drawn last by finish()."""
from t_common import *
import t_common as TC
import functools, unicodedata
from PIL import Image
from passport.util import font, ink_bounds, CONT, CAP, state_shape, fit_font, world, ISO as WID, _area, _norm
from scenes.world_data import trips_2026
from kit.text import measure
from kit.canvas import Screen, linear
from screens.r2_04_zoom_country import pin_big

COL = dict(NA=0xFFFF6A5A, SA=0xFF34D17F, EU=0xFFFFC53D, AF=0xFFFF9A3D, AS=0xFF9B8CFF, OC=0xFFFF7AB8)
CNAME = dict(NA='North America', SA='South America', EU='Europe', AF='Africa', AS='Asia')
WHITE, GROUND, SECOND = 0xFFFFFFFF, 0xFF0B0C0E, nav.SECOND
OUT = '/mnt/project-files/mockups/v6/places-styles/1-tinted-glass-'
CACHES = ('/home/user/v2/out/v5/country-stack/', '/home/user/v2/out/v4/places/')
NAME = {i: n for i, n, _ in COUNTRIES}
KEY = {i: n.lower().replace(' ', '_') for i, n, _ in COUNTRIES}
BY = {i: [c for c in cities() if c['country'] == i] for i in NAME}
MONTHS = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
# month of the latest visit where the sample data has one (trips_2026; passport/data.py for the 2025 three); the rest know only the year
MONTH = {next(i for i, n in NAME.items() if n == t['country']): t['start'][1] for t in trips_2026()} | dict(PRT=12, BHS=4, CRI=1)
TILT = dict(PER=-5, MAR=4, GBR=-4, BRA=5, MEX=-3, ISL=4, PRT=-4, BHS=5, CRI=-4, DEU=3, USA=-4, CAN=4, COL=-4)

# LAYOUT, points. A bar is 76 high (66 on the old full sheet, 88 on the old half sheet).
X, W, BH, GAP, R = 16, 370, 72, 10, 27        # same 82 pitch as before, more ground between the slabs for the glow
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


# THE GLASS. Four stops per continent, sRGB: deep (bottom of the slab), body (where words sit: white is 4.5:1 or better),
# lit (inner glow, near the edges) and pale (the rim). The continent's own colour lives in "lit" and in the glow on the ground.
JEWEL = dict(NA=((92, 6, 22), (186, 26, 44), (255, 92, 82), (255, 206, 196)), SA=((0, 46, 30), (0, 112, 62), (44, 214, 124), (190, 255, 218)),
             EU=((104, 46, 0), (156, 86, 0), (255, 186, 26), (255, 238, 176)), AF=((98, 22, 0), (180, 56, 0), (255, 142, 44), (255, 220, 178)),
             AS=((36, 22, 112), (88, 66, 208), (158, 140, 255), (224, 216, 255)), OC=((92, 6, 60), (182, 28, 112), (255, 118, 184), (255, 212, 234)))


def _lin(v): return (np.asarray(v, np.float32) / 255) ** 2.2


def _box(s, x, y, w, h, m):
    S = s.s; a = s.snapshot(); x0, y0 = max(int((x - m) * S), 0), max(int((y - m) * S), 0); x1, y1 = min(int((x + w + m) * S), a.shape[1]), min(int((y + h + m) * S), a.shape[0])
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32); return a, (slice(y0, y1), slice(x0, x1)), (xx + .5) / S - x, (yy + .5) / S - y


def _put(s, a, sl, lin):
    n = np.random.default_rng(5).random(lin.shape[:2])[..., None] - .5
    a[sl][..., :3] = np.clip(np.clip(lin, 0, 1) ** (1 / 2.2) * 255 + .5 + n * 1.3, 0, 255).astype(np.uint8); s.changed()


def spill(s, y, k, h=BH, r=R, a=.34):
    """Light that went through the slab and landed on the ground: draw every slab's spill before any slab."""
    arr, sl, px, py = _box(s, X, y, W, h, 40); back = _lin(arr[sl][..., :3])
    d = nav._sdf(px - 10, py - 7, W - 20, h - 4, r, r); g = a * np.exp(-np.clip(d + 1, 0, None) / 4.6) * np.clip(py / 30 + .15, 0, 1)
    _put(s, arr, sl, back + _lin(JEWEL[k][2]) * g[..., None])


def slab(s, y, k, h=BH, r=R, pool=((44, .5, 36, .85),)):
    """A thick piece of coloured glass. pool: where light gathers inside (x, y as a share, radius, strength), under the sticker."""
    arr, sl, px, py = _box(s, X, y, W, h, 4); back = _lin(arr[sl][..., :3]); S = s.s; e = .5
    f = lambda a, b: nav._sdf(a, b, W, h, r, r); d = f(px, py); cov = np.clip(.5 - d * S, 0, 1)
    nx, ny = f(px + e, py) - f(px - e, py), f(px, py + e) - f(px, py - e); ln = np.maximum(np.hypot(nx, ny), 1e-4); nx /= ln; ny /= ln
    dep = np.clip(-d, 0, None); lit = np.clip(-(nx * .5 + ny * .866), 0, 1); far = np.clip(nx * .5 + ny * .866, 0, 1)
    v = np.clip(py / h, 0, 1)
    # how much light is in the glass at each point: 0 deep, 1 body, 2 lit, 3 pale
    t = .97 - .60 * v ** 1.4
    t = t + .42 * np.exp(-(py / 9) ** 2)                                                # lighter toward the top
    t = t + (.80 * lit + .62 * far ** 1.5 + .22) * np.exp(-dep / 4.2)                       # the soft inner glow that makes it thick
    for a, b, q, z in pool: t = t + z * np.exp(-(((px - a) / q) ** 2 + ((py - b * h) / q) ** 2))
    t = t - .42 * np.exp(-((dep - 7.5) / 2.6) ** 2) * (.35 + .65 * far)                      # a darker band inside the edge: the bend of the slab
    t = np.clip(t, 0, 2.4); st = [_lin(q) for q in JEWEL[k]]; i = np.clip(t.astype(int), 0, 2); u = (t - i)[..., None]; ST = np.stack(st)
    g = ST[i] * (1 - u) + ST[i + 1] * u + back * .16
    # the streak: one long soft reflection just under the top edge, and a wide faint sheen falling to the right
    sx = np.clip((px - W * .27) / (W * .14), 0, 1) * np.clip((W * .93 - px) / (W * .30), 0, 1); sx = sx * sx * (3 - 2 * sx)
    g = g + (.34 * sx * np.exp(-((py - 5.4) / 1.25) ** 2))[..., None]
    q = px + (py - 0) * .75; sheen = np.exp(-((q - W * .80) / 15) ** 2) + .6 * np.exp(-((q - W * .905) / 5) ** 2)
    g = g + ST[2] * (.055 * sheen * np.exp(-(py / 74) ** 2))[..., None]
    # rim: a crisp line, near white at the top left, coloured at the lower right
    line = np.clip(1.25 - np.abs(dep - .62) / .42, 0, 1); left = np.clip(1.12 - px / W * .55, 0, 1)
    g = g + (ST[3] * .55 + .45) * (line * (.05 + .85 * lit ** 1.3 * left))[..., None] + ST[2] * (line * .55 * far ** 1.6)[..., None]
    _put(s, arr, sl, back * (1 - cov[..., None]) + np.clip(g, 0, 1) * cov[..., None])


def seen(s, t, x, y, size, color=WHITE, align='left', w=None):
    """Log the contrast of words about to be drawn (baseline y), on the glass as it is."""
    w = w or measure(t, size=size, width='normal', weight='semibold'); nav._seen(s, t, x - (w if align == 'right' else 0), y - size * .72, w, size * .72, color)


def bar(s, y, i):
    """One country: sticker, name, city count, last visit, caret."""
    slab(s, y, CONT[i]); cy = y + BH / 2; x = 114
    if y > CUT - 1: return cy
    f = fit_font(NAME[i], X + W - 48 - x, 26, 20, hi=112.5); b = ink_bounds(NAME[i], f); t = ncity(len(BY[i]))
    seen(s, NAME[i], x, cy - 1, 26, w=b.width()); seen(s, t, x, cy + 22, 16.5, SOFT); seen(s, when(i), X + W - 44, cy + 22, 16.5, SOFT, 'right')
    s.c.drawString(NAME[i], x - b.left(), cy - 1, f, paint(WHITE)); mid(s, t, x, cy + 22, 16.5, SOFT, weight='semibold')
    mid(s, when(i), X + W - 44, cy + 22, 16.5, SOFT, weight='semibold', align='right')
    icon(s, 'caret-right', X + W - 25, cy + .5, 15, WHITE, rotate=90); return cy


SOFT = T.rgba(T.WHITE, .94)


def seat(s, i, cx, cy, h, tilt, maxw, dy=4.5, blur=4.5, a=.62):
    """The sticker's own shadow on the glass, in the sticker's exact outline, then the sticker."""
    f = skia.ImageFilters.DropShadowOnly(0, dy * 3, blur * 3, blur * 3, skia.ColorSetARGB(int(a * 255), 8, 4, 10)); g = skia.ImageFilters.DropShadowOnly(0, 3, 2.4, 2.4, skia.ColorSetARGB(110, 8, 4, 10))
    for z in (f, g): s.c.save(); s.c.resetMatrix(); s.c.saveLayer(None, skia.Paint(ImageFilter=z)); s.c.scale(3, 3); sticker(s, i, cx, cy, h, tilt, maxw); s.c.restore(); s.c.restore()
    sticker(s, i, cx, cy, h, tilt, maxw)


def bar_sticker(s, y, i): seat(s, i, 64, y + BH / 2, 80, TILT.get(i, 0), 84)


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


def close_button(s, y):
    """Collapse: a chevron-up on a small raised disc of lighter glass (36 across, 44 to touch)."""
    x, yy = X + W - 31, y + 31; c = s.c
    c.drawCircle(x, yy + 2, 18, paint(T.BLACK, .28, blur=3)); c.drawCircle(x, yy, 18, paint(shader=linear(0, yy - 18, 0, yy + 18, [0x4AFFFFFF, 0x24FFFFFF])))
    c.drawCircle(x, yy, 17.6, paint(stroke=.9, shader=linear(x - 12, yy - 17, x + 10, yy + 17, [0xD8FFFFFF, 0x30FFFFFF, 0x66FFFFFF], [0, .6, 1]))); s.changed(); icon(s, 'caret-right', x, yy - .8, 16, WHITE, weight='bold', rotate=-90)


def pin(s, x, y, k, r=6.0):
    """A white pin, tip at x, y: a dark tint of the glass for its eye and its thin edge."""
    c = s.c; hy = y - r * 2.05; p = skia.Path(); p.addCircle(x, hy, r); q = skia.Path(); q.moveTo(x - r * .74, hy + r * .67); q.quadTo(x - r * .2, y - r * .5, x, y); q.quadTo(x + r * .2, y - r * .5, x + r * .74, hy + r * .67); q.close()
    p = skia.Op(p, q, skia.kUnion_PathOp); d = skia.Color(*[int(v * .62) for v in JEWEL[k][0]])
    c.save(); c.translate(0, 2); c.drawPath(p, paint(d, .75, blur=2.2)); c.restore(); c.drawPath(p, paint(d, .85, stroke=1.8)); c.drawPath(p, paint(WHITE)); c.drawCircle(x, hy, r * .40, paint(d))


def inlay(s, path, y0, y1, k):
    """The country as a lighter, frosted piece set into the slab: pale and grained, lit along its upper left, dropped a little."""
    m = skia.Color(*[int(.45 * a + .55 * b) for a, b in zip(JEWEL[k][2], JEWEL[k][3])])
    c = s.c; c.save(); c.translate(0, 3); c.drawPath(path, paint(T.BLACK, .30, blur=5)); c.restore()
    c.drawPath(path, paint(shader=linear(0, y0, 0, y1, [T.rgba(m, .74), T.rgba(m, .50)])))
    c.save(); c.clipPath(path, skia.ClipOp.kIntersect, True)
    n = skia.PerlinNoiseShader.MakeFractalNoise(.9, .9, 2, 3); c.drawPaint(skia.Paint(Shader=n, Alpha=26, BlendMode=skia.BlendMode.kOverlay)); 
    c.drawPath(path, paint(stroke=2.2, shader=linear(210, y0, 370, y1, [0xE6FFFFFF, 0x66FFFFFF]))); c.restore(); s.changed()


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


def rule(s, x0, x1, y, a=.26): s.c.drawRect(skia.Rect.MakeLTRB(x0, y, x1, y + 2 / 3), paint(WHITE, a))
