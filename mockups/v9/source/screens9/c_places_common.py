"""Shared by the three Places concepts: cached Real vinyl stickers, colours, type helpers, the scroll edge."""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9']
import functools, numpy as np, skia
from kit import *
from kit import nav, nav3
from kit.nav4 import add_button4
from passport.util import font, ink_bounds, CONT, CAP, country_shape
from scenes.world_data import cities, trips_2026, COUNTRIES
from screens.r2_04_zoom_country import pin_big

COL = dict(NA=0xFFFF6A5A, SA=0xFF34D17F, EU=0xFFFFC53D, AF=0xFFFF9A3D, AS=0xFF9B8CFF, OC=0xFFFF7AB8)
CNAME = dict(NA='North America', SA='South America', EU='Europe', AF='Africa', AS='Asia')
INK, GROUND, WHITE = 0xFF14110A, 0xFF0B0C0E, 0xFFFFFFFF
SOFT = T.rgba(WHITE, .66)
M = 16
CACHE = '/home/user/v2/out/v4/places/'
OUT = '/mnt/project-files/mockups/v4/places/'
NAME = {iso: n for iso, n, _ in COUNTRIES}
KEY = {iso: n.lower().replace(' ', '_') for iso, n, _ in COUNTRIES}
BY = {iso: [c for c in cities() if c['country'] == iso] for iso in NAME}


@functools.lru_cache(None)
def _st(key):
    """(image, ink box) of one cached sticker, in px of the 1140 px sheet."""
    from PIL import Image
    a = np.asarray(Image.open(CACHE + f'st_{key}.png').convert('RGBA')); al = a[..., 3] > 200
    ys, xs = np.nonzero(al); box = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
    return skia.Image.fromarray(np.ascontiguousarray(a), skia.kRGBA_8888_ColorType), box


def sticker(s, iso, cx, cy, h, tilt=0):
    """The country's sticker with its visible art `h` pt high, centred on cx, cy. Returns its width."""
    im, (x0, y0, x1, y1) = _st(KEY[iso]); k = h / (y1 - y0); c = s.c
    c.save(); c.translate(cx, cy); c.rotate(tilt); c.scale(k, k); c.translate(-(x0 + x1) / 2, -(y0 + y1) / 2)
    c.drawImage(im, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), skia.Paint(AntiAlias=True)); c.restore(); s.changed()
    return (x1 - x0) * k


def big(s, t, x, y, size, color=WHITE, wdth=112.5, wght=700, align='l'):
    """Mona Sans line hung by its ink on x. Returns the ink width."""
    f = font(size, wdth, wght); b = ink_bounds(t, f); w = b.width()
    x0 = x - b.left() - dict(l=0, c=w / 2, r=w)[align]
    s.c.drawString(t, x0, y, f, paint(color)); s.changed(); return w


def marker(s, x, y, h=17.):
    k = h / (7.2 * 3.05 + 1.6); s.c.save(); s.c.translate(x, y); s.c.scale(k, k); pin_big(s, 0, 0, r=7.2); s.c.restore()


def chrome(s, tab=1):
    from v3_06_places import edge
    edge(s); nav3.tab_bar3(s, tab); add_button4(s); status_bar(s); home_indicator(s)
