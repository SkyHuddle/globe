"""Shared by the Country stack screens (b_country_stack_1 to 5): bars, stickers, order, control row, fades.
Chrome (globe, sheet, header, buttons) comes from b_common.py."""
from b_common import *
import functools, unicodedata
from PIL import Image
from passport.util import font, ink_bounds, CONT, CAP, country_shape, state_shape, fit_font
from scenes.world_data import trips_2026
from kit.text import measure
from screens.r2_04_zoom_country import pin_big

COL = dict(NA=0xFFFF6A5A, SA=0xFF34D17F, EU=0xFFFFC53D, AF=0xFFFF9A3D, AS=0xFF9B8CFF, OC=0xFFFF7AB8)
CNAME = dict(NA='North America', SA='South America', EU='Europe', AF='Africa', AS='Asia')
WHITE = 0xFFFFFFFF
OUT = '/mnt/project-files/mockups/v5/country-stack/'
CACHES = ('/home/user/v2/out/v9/stickers/9/', '/home/user/v2/out/v5/country-stack/', '/home/user/v2/out/v4/places/')
NAME = {i: n for i, n, _ in COUNTRIES}
KEY = {i: n.lower().replace(' ', '_') for i, n, _ in COUNTRIES}
BY = {i: [c for c in cities() if c['country'] == i] for i in NAME}
MONTHS = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
# month of the latest visit where the sample data has one (trips_2026; passport/data.py for the 2025 three); the rest know only the year
MONTH = {next(i for i, n in NAME.items() if n == t['country']): t['start'][1] for t in trips_2026()} | dict(PRT=12, BHS=4, CRI=1)
X, W, BAR, GAP, R = BAR_X, BAR_W, 66, 6, 24
TILT = dict(PER=-5, MAR=4, GBR=-4, BRA=5, MEX=-3, ISL=4, PRT=-4, BHS=5, CRI=-4, DEU=3, USA=-4, CAN=4, COL=-4)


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


def bar(s, y, i, path=None):
    """One country: sticker, name, city count, last visit, caret. The date shares the second line, so a long name has the whole first. The sticker is a little taller than the bar."""
    s.c.drawPath(path or rrect(X, y, W, BAR, R), paint(COL[CONT[i]])); cy = y + BAR / 2
    f = fit_font(NAME[i], X + W - 46 - 104, 24, 20, hi=112.5); b = ink_bounds(NAME[i], f)
    s.c.drawString(NAME[i], 104 - b.left(), cy - .5, f, paint(INK)); mid(s, ncity(len(BY[i])), 104, cy + 20, 15.5, weight='semibold')
    mid(s, when(i), X + W - 40, cy + 20, 15.5, weight='semibold', align='right')
    icon(s, 'caret-right', X + W - 23, cy + .5, 14, INK, rotate=90); return cy


def bar_sticker(s, y, i): sticker(s, i, 60, y + BAR / 2, 70, TILT.get(i, 0), maxw=74)


def field_row(s, y, label):
    """The search field, as b_common draws it, sharing its row with the one order control."""
    mw = measure(label, size=15.5, width='normal', weight='semibold'); w = 16 + mw + 8 + 10 + 15; x = X + W - w; fw = x - 8 - X
    s.c.drawPath(rrect(X, y, fw, 44, 22), paint(T.WHITE, .13)); s.changed(); icon(s, 'magnifying-glass', 38, y + 22, 19, nav.SECOND, weight='bold')
    text(s, 'Search your places', 56, y + 28, size=17, weight='medium', color=nav.SECOND, **MONA)
    nav.dark_glass(s, x, y, w, 44, shadow=0, tint=.70); nav._seen(s, label, x + 16, y + 16, mw, 13, T.WHITE)
    mid(s, label, x + 16, y + 27.5, 15.5, WHITE, 'semibold', optical=False); icon(s, 'caret-right', x + w - 20, y + 22.8, 12, WHITE, rotate=90); s.changed()


def fade(s, glass, y0, y1, up=False):
    """What runs off an edge of the list sinks into the glass: down from y0 to y1, or up (y1 clear, y0 gone)."""
    a = s.snapshot(); p, q = int(y0 * 3), int(y1 * 3); k = np.clip(np.arange(q - p) / (q - p), 0, 1)[:, None, None]
    if up: k = 1 - k
    k = k * k * (3 - 2 * k); a[p:q, :, :3] = (a[p:q, :, :3] * (1 - k) + glass[p:q, :, :3] * k + .5).astype(np.uint8); s.changed()


def pin(s, x, y, h=19.):
    k = h / (7.2 * 3.05 + 1.6); s.c.save(); s.c.translate(x, y); s.c.scale(k, k); pin_big(s, 0, 0, r=7.2); s.c.restore()


def shape(rings, cx, cy, k):
    p = skia.Path()
    for r in rings: p.addPoly([skia.Point(cx + float(a) * k, cy + float(b) * k) for a, b in r], True)
    return p


def plain(t): return ''.join(k for k in unicodedata.normalize('NFD', t) if unicodedata.category(k) != 'Mn').lower()


def rule(s, x0, x1, y, a=.30): s.c.drawRect(skia.Rect.MakeLTRB(x0, y, x1, y + 2 / 3), paint(INK, a))


def ground():
    """b_common's globe at the full stop (dimmed .3, counts on), rendered once and kept: the globe costs a lot of memory."""
    f = CACHES[0] + 'globe-full.npy'
    if not os.path.exists(f): np.save(f, globe_screen(dim=.3).snapshot()[..., :3])
    s = Screen(); s.blit(np.load(f), 0, 0); s.changed(); wheel_button(s); return s
