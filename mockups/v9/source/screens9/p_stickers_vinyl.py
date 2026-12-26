"""The same 20 stickers with the second pass: p_stickers_art's drawings, a calmer lower lip under every name, and a smoother cut line. Same call as stickers2/vinyl.
Everything is set on the imported modules at run time; no file of stickers2 changes. old(k): draw k's NEW cut with its OLD drawing (for the cut-line test)."""
import sys, inspect; sys.path[:0] = ['/home/user/v2/screens9', '/home/user/v2/stickers9']
import numpy as np
from scipy import ndimage as ndi
import vinyl, style_b as B, vinyl_oceania, p_stickers_art as A
COUNTRIES, EXTRA, NAMES = vinyl.COUNTRIES, vinyl.EXTRA, vinyl.NAMES
# 1. the ink plate: solid along its foot, so the dark lip under a name is one even line instead of a bump per letter
LIP = 3.0
src = inspect.getsource(B.lettering).replace('bot(u) + 1.7', f'bot(u) + {LIP} * np.clip(min(u - .015, .985 - u) / .06, 0, 1) ** .5').replace('np.linspace(0.075, 0.925, 40)', 'np.linspace(0.015, 0.985, 90)'); assert f'{LIP} *' in src
exec(compile(src, 'p_lettering', 'exec'), B.__dict__)
for m in (vinyl.vinyl_americas, vinyl.vinyl_mixed, vinyl.vinyl_europe_west): m.lettering = B.lettering
# the two names that were squeezed far narrower than the rest: lower, wider letters
_mx, _ec = vinyl.vinyl_mixed.lettering, vinyl.vinyl_europe_central.lettering; sin = lambda u: np.sin(np.pi * np.clip(u, 0, 1))
def _col(c, t, x0, x1, top, bot, *a, **k): return _ec(c, t, x0, x1, lambda u: top(u) + 4.5, bot, *a, wdth=78, gap=2.4, wght=820) if t == 'COLOMBIA' else _mx(c, t, x0, x1, top, bot, *a, **k)
def _ned(c, t, x0, x1, top, bot, *a, **k): return _ec(c, t, x0, x1, (lambda u: top(u) + 3.6) if t == 'NETHERLANDS' else top, bot, *a, **k)
vinyl.vinyl_mixed.lettering, vinyl.vinyl_europe_central.lettering = _col, _ned
# 2. the cut: valleys bridged wider, bumps shaved to a broad radius, and still never closer to the ink than KEEP
CLOSE, OPEN, FOOT, KEEP, SOFT = 20., 9., 70., 4.2, 1.5
def _dt(m): return ndi.distance_transform_edt(m)
def _cut(alpha, k):
    """As style_b._cut (signed distance, positive inside). Worked out at 4 px a unit, whatever the size drawn, so one sticker has one outline everywhere."""
    q = 4.; f = q / k; a = ndi.zoom(alpha, f, order=1) > .5 if abs(f - 1) > 1e-6 else alpha > .5
    pad = int(FOOT * q) + 8; a = np.pad(a, pad); d = _dt(~a); big = lambda r: _dt(ndi.binary_fill_holes(d < (B.BORDER + r) * q)) - r * q      # closing: offset out, then back
    s = big(CLOSE) > 0; ys = np.nonzero(a.any(1))[0]; foot = np.arange(a.shape[0]) > ys[-1] - 9 * q      # the foot of the sticker, under the name, gets the longest ruler
    s |= (big(FOOT) > 0) & foot[:, None]
    o = _dt(_dt(s) <= OPEN * q) < OPEN * q if False else _dt(~(_dt(s) > OPEN * q)) <= OPEN * q           # opening: no bump sharper than OPEN
    s = o | (d < KEEP * q)
    g = lambda m, w: ndi.gaussian_filter((_dt(m) - _dt(~m)).astype(np.float32), w * q)
    z = g(s, SOFT); z = np.maximum(z, B.BORDER * .74 * q - d.astype(np.float32)); z = ndi.gaussian_filter(z, .5 * q)[pad:-pad, pad:-pad]
    if abs(f - 1) > 1e-6: z = ndi.zoom(z, (alpha.shape[0] / z.shape[0], alpha.shape[1] / z.shape[1]), order=1)[:alpha.shape[0], :alpha.shape[1]]
    return z / q * k
OLD_CUT, OLD_ART = B._cut, dict(B.ART); B._cut = _cut
# 3. the drawings; a fold means "has a photo", so none is baked in
B.ART.update(japan=(A.japan, -2.5), greece=(A.greece, -1.8), united_kingdom=(A.united_kingdom, 1.2), costa_rica=(A.costa_rica, -1.5))
B.FOLD.clear(); B._bounds.cache_clear()
def draw(canvas, country, cx, cy, size): return B.draw(canvas, country, cx, cy, size)
