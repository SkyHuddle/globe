"""Shared by the Places tab screens (s2_places_1 and 2): the Country stack, full screen, under a "Places" title.
STYLE 2, dark cards: colour only as light. Chrome (tab bar, plus) comes from t_common.py and is drawn last by finish()."""
from t_common import *
import t_common as TC
import functools, unicodedata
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
X, W, BH, GAP, R = 16, 370, 74, 8, 24
SOFT2, CARD_T, CARD_B = 0xFFBCC0C9, 0xFF1D1F25, 0xFF15171B      # soft grey words; the card, top and bottom
LIGHT = {COL['EU']: 0xFFFFBA34, COL['AF']: 0xFFFF7F22}          # yellow thinned over near-black turns olive, so its wash (never the rail) is a touch warmer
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


def grad(p0, p1, cols, pos=None): return skia.GradientShader.MakeLinear([skia.Point(*p0), skia.Point(*p1)], cols, pos)


def card(s, y, h, col, r=R, wash=(236, None), power=.52):
    """The dark card: soft shadow, near-black body, the colour as light from the left, a lit hairline, the rail.
    wash = how far the light reaches to the right and (None: the whole height) down."""
    c = s.c; p = rrect(X, y, W, h, r); reach, deep = wash
    c.save(); c.clipPath(p, skia.ClipOp.kDifference, True); c.translate(0, 5); c.drawPath(p, paint(0xFF000000, .60, blur=7)); c.restore()
    c.drawPath(p, paint(shader=grad((0, y), (0, y + min(h, 140)), [CARD_T, CARD_B])))
    c.save(); c.clipPath(p, True)
    ry = deep or h * .98; cy = y + (h / 2 if deep is None else 34)
    st = [0, .12, .25, .40, .55, .70, .85, 1]; fall = [power * (.5 + .5 * np.cos(np.pi * t)) ** 1.15 for t in st]        # a smooth falloff, no visible edge
    m = skia.Matrix(); m.setScale(1, ry / reach, 0, cy); m.postTranslate(0, 0)
    g = skia.GradientShader.MakeRadial(skia.Point(X + 4, cy), reach, [T.rgba(LIGHT.get(col, col), float(f)) for f in fall], st, skia.TileMode.kClamp, 0, m)
    c.drawRect(skia.Rect.MakeXYWH(X, y, W, h), paint(shader=g))
    c.restore()
    e = rrect(X + 1 / 3, y + 1 / 3, W - 2 / 3, h - 2 / 3, r - 1 / 3)
    c.drawPath(e, paint(stroke=2 / 3, shader=grad((0, y), (0, y + min(h, 160)), [T.rgba(WHITE, .22), T.rgba(WHITE, .09)])))
    c.drawPath(e, paint(stroke=2 / 3, shader=grad((X, 0), (X + 150, 0), [T.rgba(col, .55), T.rgba(col, 0)])))
    rail = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(X + 7, y + 15, 5, h - 30), 2.5, 2.5)
    c.save(); c.clipPath(p, True); c.drawRRect(rail, paint(col, .75, blur=6)); c.restore(); c.drawRRect(rail, paint(col)); s.changed()


def bar(s, y, i):
    """One country: rail and glow, name in white, city count and last visit in soft grey, caret in the continent colour."""
    col = COL[CONT[i]]; card(s, y, BH, col); cy = y + BH / 2; x = 126
    if y + 16 > GLASS - 2: return cy      # its words sit wholly under the glass: leave them out rather than show a ghost of letter tops
    f = fit_font(NAME[i], X + W - 46 - x, 26, 20, hi=112.5); b = ink_bounds(NAME[i], f)
    s.c.drawString(NAME[i], x - b.left(), cy - 1, f, paint(WHITE)); mid(s, ncity(len(BY[i])), x, cy + 22, 16, SOFT2)
    mid(s, when(i), X + W - 46, cy + 22, 16, SOFT2, align='right')
    icon(s, 'caret-right', X + W - 25, cy + .5, 16, col, rotate=90); return cy


def bar_sticker(s, y, i): sticker(s, i, 75, y + BH / 2, 81, TILT.get(i, 0), maxw=84)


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
    """Collapse: a chevron-up in the continent colour in a quiet lighter circle (36 across, 44 to touch)."""
    x, yy = X + W - 31, y + 31; s.c.drawCircle(x, yy, 18, paint(WHITE, .11)); s.c.drawCircle(x, yy, 17.7, paint(WHITE, .14, stroke=2 / 3)); s.changed(); icon(s, 'caret-right', x, yy - .8, 16, col, weight='bold', rotate=-90)


def pin(s, x, y, r=5.3):
    """A dark pin ringed white, tip at x, y."""
    c = s.c; hy = y - r * 2.05; p = skia.Path(); p.addCircle(x, hy, r); q = skia.Path(); q.moveTo(x - r * .74, hy + r * .67); q.quadTo(x - r * .2, y - r * .5, x, y)
    q.quadTo(x + r * .2, y - r * .5, x + r * .74, hy + r * .67); q.close(); p = skia.Op(p, q, skia.kUnion_PathOp)
    c.drawPath(p, paint(0xFF000000, .5, stroke=4, blur=1.4)); c.drawPath(p, paint(WHITE, stroke=3)); c.drawPath(p, paint(INK)); c.drawCircle(x, hy, r * .36, paint(WHITE)); s.changed()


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


def rule(s, x0, x1, y, a=.15): s.c.drawRect(skia.Rect.MakeLTRB(x0, y, x1, y + 2 / 3), paint(WHITE, a))
