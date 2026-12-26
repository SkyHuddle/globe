"""Style 3, luggage tags and tickets. Copy of t_places_tab_common.py with a new surface: card stock tags.
The Country stack, full screen, under a "Places" title.
Adapted from b_country_stack_common.py. Chrome (tab bar, plus) comes from t_common.py and is drawn last by finish()."""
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
OUT = '/mnt/project-files/mockups/v6/places-styles/3-luggage-tags-'
CACHES = ('/home/user/v2/out/v5/country-stack/', '/home/user/v2/out/v4/places/')
NAME = {i: n for i, n, _ in COUNTRIES}
KEY = {i: n.lower().replace(' ', '_') for i, n, _ in COUNTRIES}
BY = {i: [c for c in cities() if c['country'] == i] for i in NAME}
MONTHS = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
# month of the latest visit where the sample data has one (trips_2026; passport/data.py for the 2025 three); the rest know only the year
MONTH = {next(i for i, n in NAME.items() if n == t['country']): t['start'][1] for t in trips_2026()} | dict(PRT=12, BHS=4, CRI=1)
TILT = dict(PER=-5, MAR=4, GBR=-4, BRA=5, MEX=-3, ISL=4, PRT=-4, BHS=5, CRI=-4, DEU=3, USA=-4, CAN=4, COL=-4)

# LAYOUT, points. A bar is 76 high (66 on the old full sheet, 88 on the old half sheet).
X, W, BH, GAP, R = 16, 370, 75, 7, 9
TX = 20                                   # the title's left edge; words inside an opened card start at 34
TOP = 207                                 # the first bar, list at rest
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


CARD, EDGE, TINT = 0xFFF6F1E7, 0xFFC9BFAD, 0xFF665F53      # card stock; the cut edge under it; small printed labels (5.6:1 on the card)
STUB = X + W - 50                         # where a bar's tear line runs


def mono(size, wdth=87.5, wght=600):
    from passport.util import CACHE
    p = f'{CACHE}/Martian-{wdth}-{wght}.ttf'
    if not os.path.exists(p):
        from fontTools.ttLib import TTFont
        from fontTools.varLib import instancer
        instancer.instantiateVariableFont(TTFont('/home/user/v2/fonts/ofl_martianmono_MartianMono[wdth,wght].ttf'), dict(wdth=wdth, wght=wght)).save(p)
    f = skia.Font(skia.Typeface.MakeFromFile(p), size); f.setSubpixel(True); f.setLinearMetrics(True); f.setHinting(skia.FontHinting.kNone); f.setEdging(skia.Font.Edging.kAntiAlias); return f


def data(s, t, x, y, size=14, color=INK, align='left', wght=600, wdth=87.5):
    """Printed ticket data. Returns its width."""
    f = mono(size, wdth, wght); words = t.split(' '); gap = size * .42           # a full mono space is a hole in the line
    ws = [f.measureText(k) for k in words]; w = sum(ws) + gap * (len(ws) - 1); x -= {'left': 0, 'right': w, 'center': w / 2}[align]
    for k, q in zip(words, ws): s.c.drawString(k, x, y, f, paint(color)); x += q + gap
    s.changed(); return w


def field(s, label, value, x, y, size=14.5):
    """A small label with its value printed under it; y is the value's baseline."""
    data(s, label, x, y - size - 2.2, 11, TINT, wght=500, wdth=75); data(s, value, x, y, size)


def circles(L):
    p = skia.Path()
    for x, y, r in L: p.addCircle(x, y, r)
    return p


def minus(p, q): return skia.Op(p, q, skia.kDifference_PathOp)


def tag(x, y, w, h, hole, clip=17, clips='lt lb', r=9, tear=None, tear_y=None):
    """The cut of a tag: clipped corners at the hole's end, small round ones elsewhere, a real hole, a real row of perforations."""
    cl = clips.split(); p = skia.Path(); k = 5                        # k softens the clipped corners
    P = [(x, y, 'lt'), (x + w, y, 'rt'), (x + w, y + h, 'rb'), (x, y + h, 'lb')]; pts = []
    dirs = {'lt': ((0, 1), (1, 0)), 'rt': ((-1, 0), (0, 1)), 'rb': ((0, -1), (-1, 0)), 'lb': ((1, 0), (0, -1))}
    for px, py, n in P:
        (ix, iy), (ox, oy) = dirs[n]
        if n in cl: pts += [(px + ix * clip, py + iy * clip, k), (px + ox * clip, py + oy * clip, k)]
        else: pts.append((px, py, r))
    n = len(pts); st = ((pts[0][0] + pts[-1][0]) / 2, (pts[0][1] + pts[-1][1]) / 2); p.moveTo(*st)
    for j in range(n): ax, ay, rr = pts[j]; bx, by, _ = pts[(j + 1) % n]; p.arcTo(ax, ay, bx, by, rr) if j < n - 1 else p.arcTo(ax, ay, *st, rr)
    p.close(); p = minus(p, circles([(*hole, 5.4)]))
    if tear: ys = np.arange(y + 11.5, y + h - 8, 5.2); ys += (y + h / 2) - ys.mean(); p = minus(p, circles([(tear, float(v), 1.35) for v in ys] + [(tear, y, 4.2), (tear, y + h, 4.2)]))
    if tear_y: xs = np.arange(x + 13, x + w - 9, 5.4); xs += (x + w / 2) - xs.mean(); p = minus(p, circles([(float(v), tear_y, 1.35) for v in xs] + [(x, tear_y, 6.5), (x + w, tear_y, 6.5)]))
    return p


@functools.lru_cache(None)
def grain():
    """Paper: fine fibre noise, a few levels up and down, no stains."""
    from scipy import ndimage as ndi
    g = np.random.default_rng(3); n = g.normal(size=(2622, 1206)); n = .55 * n + 1.9 * ndi.gaussian_filter(n, (.7, 1.6)) + 2.2 * ndi.gaussian_filter(g.normal(size=n.shape), 2.4); n /= n.std()
    a = np.zeros((*n.shape, 4), np.uint8); a[..., 3] = np.clip(np.where(n > 0, 6, 2.0) * np.abs(n), 0, 28); v = np.where(n > 0, a[..., 3], 0); a[..., :3] = v[..., None]
    return skia.Image.fromarray(np.ascontiguousarray(a), skia.kRGBA_8888_ColorType)


def card(s, p, block, col, hole):
    """Put a tag on the ground: shadow, the card's cut edge, the card, the ink block, the grain, the hole's reinforcing ring."""
    c = s.c; c.save(); c.translate(0, 3.5); c.drawPath(p, paint(T.BLACK, .6, blur=5)); c.restore()
    c.save(); c.translate(0, 1.5); c.drawPath(p, paint(EDGE)); c.restore(); c.drawPath(p, paint(CARD))
    c.save(); c.clipPath(p, True); c.drawPath(block, paint(col)); c.save(); c.scale(1 / 3, 1 / 3); c.drawImage(grain(), 0, 0); c.restore()
    c.save(); c.translate(0, 1); c.drawPath(p, paint(T.WHITE, .55, stroke=1)); c.restore(); c.restore()
    ring = minus(circles([(*hole, 10.2)]), circles([(*hole, 5.4)])); c.save(); c.translate(0, .7); c.drawPath(ring, paint(INK, .28, blur=.8)); c.restore()
    c.drawPath(ring, paint(0xFFFFFCF5)); s.changed()


def box(x0, y0, x1, y1):
    p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(x0, y0, x1, y1)); return p


TEXT = 130                                # where a bar's words start


def bar(s, y, i):
    """One country as a tag: coloured, punched end; sticker; name; two printed fields; a stub that tears off with the caret on it."""
    cy = y + BH / 2; hole = (34.5, cy); b = box(X, y, 78, y + BH)
    card(s, tag(X, y, W, BH, hole, tear=STUB), b, COL[CONT[i]], hole)
    f = fit_font(NAME[i], STUB - 9 - TEXT, 25, 20, wght=800, hi=112.5); b = ink_bounds(NAME[i], f); s.c.drawString(NAME[i], TEXT - b.left(), y + 30, f, paint(INK))
    field(s, 'CITIES', str(len(BY[i])), TEXT, y + 64.5); field(s, 'LAST', when(i).upper(), TEXT + 62, y + 64.5)
    icon(s, 'caret-right', (STUB + X + W) / 2, cy + .5, 17, INK, weight='bold', rotate=90); return cy


def bar_sticker(s, y, i): sticker(s, i, 84, y + BH / 2, 77, TILT.get(i, 0), maxw=74)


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


def close_button(s, x, y, col=CARD):
    """Collapse: a chevron-up in a small near-black circle on the ticket's printed band (34 across, 44 to touch)."""
    s.c.drawCircle(x, y, 17, paint(INK)); s.changed(); icon(s, 'caret-right', x, y - .8, 16, col, weight='bold', rotate=-90)


def pin(s, x, y, h=19., fill=WHITE):
    k = h / (7.2 * 3.05 + 1.6); s.c.save(); s.c.translate(x, y); s.c.scale(k, k); pin_big(s, 0, 0, r=7.2, fill=fill); s.c.restore()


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
