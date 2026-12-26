"""Tabs version (copied from b_pull_a_pin_common.py). Shared by the five Pull a pin screens: cached globes, the turned-to-Australia ground, the spread, counts, toast, sticker, finger."""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
from t_common import *; from b_common import _rings, _vec
import hashlib, json
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from kit.text import measure
from screens.r2_04_zoom_country import pin_big
from screens.r4_05_new_before import CAMERA as AUS_CAMERA, SYDNEY

OUT = '/mnt/project-files/mockups/v6/pull-a-pin/'; SCRATCH = '/home/user/v2/out/v5/pull-a-pin/'          # v5's cached globes, read only
PINK = 0xFFFF7AB8; BIG = dict(width='semiexpanded', weight='bold'); VISITED = [k for k, *_ in COUNTRIES]
HOME = ADD_C                                                       # (350, 822), where the plus lives


def aus(extra=()):
    """(globe, pixels) of the globe turned to Australia; extra=('AUS',) fills it."""
    g = Globe(1206, 2622, **AUS_CAMERA); f = SCRATCH + 'aus-' + ''.join(extra) + '.npy'
    if os.path.exists(f): return g, np.load(f)
    a = g.render(VISITED + list(extra), STATES); np.save(f, a); return g, a


def masks(g, iso='AUS', line=2.6):
    """Full-screen coverage of a country and of its outline (specks of islands get no outline)."""
    x0, y0, x1, y1 = g._ground()['box']; m = np.zeros((2622, 1206), np.float32); e = m.copy(); m[y0:y1, x0:x1] = g._cover(g._path(_rings(iso)))
    e[y0:y1, x0:x1] = g._cover(g._path([p for p in _rings(iso) if len(p[0]) > 60]), line); return m, e


def arc(g, lat, lon):
    """Angle in degrees on the sphere from a place, for every pixel; rings drawn from it lie on the globe."""
    yy, xx = np.mgrid[0:2622, 0:1206].astype(np.float32); X, Y = (xx + .5 - g.cx) / g.R, -(yy + .5 - g.cy) / g.R; q = X * X + Y * Y; Z = np.sqrt(np.clip(1 - q, 0, 1))
    v = _vec(np.array([lat]), np.array([lon]))[0]; d = np.degrees(np.arccos(np.clip(X * (v @ g.r) + Y * (v @ g.u) + Z * (v @ g.f), -1, 1))); d[q > 1] = 180; return d


def travel(m, ox, oy, q=5):
    """How far the colour has to run over land from the pin, in px. It runs a little faster along the shore and over low ground."""
    f = SCRATCH + 'travel2.npy'
    if os.path.exists(f): return np.load(f)
    h, w = 2622 // q, 1206 // q; M = m[:h * q, :w * q].reshape(h, q, w, q).mean((1, 3)) > .4; idx = -np.ones((h, w), int); idx[M] = np.arange(M.sum())
    inland = ndi.distance_transform_edt(M) * q; rng = np.random.default_rng(4); n = ndi.gaussian_filter(rng.standard_normal((h, w)), 13); n /= n.std()
    slow = (1 + .30 * np.clip(inland / 110, 0, 1)) * np.exp(.30 * n); I, J, C = [], [], []
    for dy, dx in ((0, 1), (1, 0), (1, 1), (1, -1), (1, 2), (2, 1), (1, -2), (2, -1)):
        a = idx[max(0, -dy):h - max(0, dy), max(0, -dx):w - max(0, dx)]; b = idx[max(0, dy):, max(0, dx):w + min(0, dx)][:a.shape[0], :a.shape[1]]
        sa = slow[max(0, -dy):h - max(0, dy), max(0, -dx):w - max(0, dx)]; ok = (a >= 0) & (b >= 0); I.append(a[ok]); J.append(b[ok]); C.append(np.hypot(dx, dy) * q * sa[ok])
    N = int(M.sum()); G = coo_matrix((np.concatenate(C), (np.concatenate(I), np.concatenate(J))), (N, N)).tocsr()
    ys, xs = np.nonzero(M); s0 = np.argmin((ys * q - oy) ** 2 + (xs * q - ox) ** 2); D = dijkstra(G, directed=False, indices=s0)
    far = np.isinf(D); D[far] = np.hypot(ys[far] * q - oy, xs[far] * q - ox) * 1.35                                      # Tasmania: over the water
    T_ = np.zeros((h, w)); T_[M] = D; i = ndi.distance_transform_edt(~M, return_distances=False, return_indices=True); T_ = T_[tuple(i)]; T_ = ndi.gaussian_filter(T_, 1.6)
    big = ndi.zoom(T_, q, order=1); out = np.full((2622, 1206), 9e3, np.float32); out[:big.shape[0], :big.shape[1]] = big; np.save(f, out); return out


def screen(a, g):
    s = Screen(); s.blit(np.clip(a + .5, 0, 255).astype(np.uint8), 0, 0); s.globe = g; return s


def tokyo(s):
    x, y, _ = at(s, 35.68, 139.69); marker(s, x, y); s.changed()


def counts(s, values, cols=(T.WHITE,) * 3):
    for i, (n, word) in enumerate(zip(values, ('countries', 'states', 'cities'))):
        x = 201 + (i - 1) * 116; text(s, str(n), x, 98, size=44, tracking_em=-.025, align='center', color=cols[i], **BIG)
        text(s, word, x, 118, size=16, width='semiexpanded', weight='semibold', tracking_em=-.005, align='center')


def _undo(s, x, cy, h=38):
    """The Undo capsule, right edge at x (the finger gets 44 pt)."""
    u = measure('Undo', size=16, weight='semibold', **MONA) + 32; s.c.drawPath(capsule(x - u, cy - h / 2, u, h), paint(T.WHITE, .17)); s.changed()
    text(s, 'Undo', x - u / 2, cy + 5.6, size=16, weight='semibold', align='center', **MONA); return u


def toast(s, words, h=52):
    """One glass capsule, its foot on the 779 line: what happened, and Undo."""
    a = measure(words, size=17, weight='semibold', **MONA); u = measure('Undo', size=16, weight='semibold', **MONA) + 32; w = 22 + a + 18 + u + 7; x = 201 - w / 2; y = FLOAT_BOTTOM - h
    nav.dark_glass(s, x, y, w, h, tint=.55); text(s, words, x + 22, y + h / 2 + 6, size=17, weight='semibold', **MONA); _undo(s, x + w - 7, y + h / 2)


def toast_new(s, words, lines, size=15, h=90):
    """The new-country toast, as wide as the bar and plus together: what happened, Undo, and the one line about the sticker (on two rows)."""
    x, w = 21, 360; y = FLOAT_BOTTOM - h; nav.dark_glass(s, x, y, w, h, rt=31, rb=31, tint=.58); u = _undo(s, x + w - 14, y + h / 2, 42)
    text(s, words, x + 22, y + 32, size=20, tracking_em=-.008, **BIG); n = max(measure(t, size=size, weight='medium', **MONA) for t in lines); print('lines', n, 'of', w - 22 - 14 - u - 10); assert n < w - 22 - 14 - u - 10
    for i, t in enumerate(lines): nav._seen(s, t, x + 22, y + 43 + 19 * i, n, 12, T.WHITE); text(s, t, x + 22, y + 54 + 19 * i, size=size, weight='medium', **MONA)


def finger(s, x, y, r=27):
    """Only for the picture: where the finger is."""
    s.c.drawCircle(x, y, r, paint(T.WHITE, .26)); s.c.drawCircle(x, y, r, paint(T.WHITE, .72, stroke=1.5)); s.changed()


def ring(img, d, r, w, a, col=(255, 255, 255)):
    """A soft ring r degrees out on the sphere, w degrees wide, strength a."""
    k = (np.exp(-((d - r) / w) ** 2) * a)[..., None]; return img + (np.array(col, np.float32) - img) * k
