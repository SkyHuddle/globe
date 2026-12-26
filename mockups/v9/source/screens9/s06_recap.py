"""06 recap: the last frame of the year film. The year 2026 as one long exposure on the dark globe.

    cd /home/user/v2 && python3 screens/s06_recap.py [out.png]        # the scene is cached in out/s06/, --fresh redraws it

The drawing is one unbroken line of light through the year's 23 stops in date order. While the traveller stays
somewhere the line circles that place, more turns for more nights (six at most; their size is drawn, not data), so light piles up where they
lingered; long flights pass quickly and stay thin. Light adds, as on film: crossings are brighter. Nothing is blurred.
It starts at the first stop and ends at the last. The home city is neither on the line
nor among the faint older lights, and neither is anything within 160 km of it.
"""
import sys; sys.path.insert(0, '/home/user/v2')
import os, math
import numpy as np
from scipy import ndimage as ndi
from kit import *
from scenes.globe2 import Globe, vec, lin, smooth
from scenes.world_data import cities, trips_2026

OUT = '/home/user/v2/out/s06'
CAM = dict(cx=906, cy=1262, radius=950, lat0=6, lon0=-36, roll_deg=30)
KM = 1 / 6371
LINE = dict(knot=135 * KM, width=(3.0, 3.0), gain=(.62, .80), stay=(2.1, .52), old=.15)


def exposure(g, S, knot, width, gain, stay, seed=5, **_):
    """The path of the light, cut into short passes. Each pass: points (n, 3), colours, widths, strengths."""
    rng = np.random.default_rng(seed)
    P = np.array([vec(s['lat'], s['lon']) for s in S]); rgb = [lin(s['color']) for s in S]
    T = np.zeros_like(P)                                         # direction of travel at each stop
    for i in range(len(P)):
        a, b = P[max(i - 1, 0)], P[min(i + 1, len(P) - 1)]
        u = [v / max(np.linalg.norm(v), 1e-9) for v in (P[i] - a, b - P[i])]
        back = (1 - u[0] @ u[1]) / 2 if 0 < i < len(P) - 1 else 0         # 1 = turning straight back: swing round instead of a cusp
        t = u[0] + u[1] + 1.4 * back * np.cross(P[i], u[1]); t -= (t @ P[i]) * P[i]; T[i] = t / np.linalg.norm(t)
    passes = []
    for i in range(len(P)):
        # the stay: turns about the stop, in the ground plane, leaving and arriving along the line of travel
        n = min(S[i]['nights'], 7); e = T[i]; f = np.cross(P[i], e)
        if n > 1:
            m = 90 * (n - 1); a = np.linspace(0, 2 * math.pi * (n - 1), m + 1); env = np.sin(np.linspace(0, math.pi, m + 1)) ** .55
            wob = lambda k: ndi.gaussian_filter1d(rng.normal(size=m + 1), k, mode='reflect') * math.sqrt(k) * 1.9
            r = knot * (.34 + .15 * n) * env * (1 + .42 * wob(26)); sq = .66 + .24 * wob(50); tilt = a * .19 + rng.uniform(0, 6.3)
            x, y = r * np.sin(a) + knot * .25 * env * wob(50), r * sq * (1 - np.cos(a)) * .75 - r * .42
            y = y - y[0] * (1 - np.linspace(0, 1, m + 1)) - y[-1] * np.linspace(0, 1, m + 1)
            tilt = tilt * env
            X, Y = x * np.cos(tilt) - y * np.sin(tilt), x * np.sin(tilt) + y * np.cos(tilt)
            Q = P[i] + X[:, None] * e + Y[:, None] * f
            for j in range(0, m, 45):
                passes.append((Q[j:j + 46], np.repeat(rgb[i][None], len(Q[j:j + 46]), 0), None))
        if i == len(P) - 1: break
        A, B = P[i], P[i + 1]; om = math.acos(float(np.clip(A @ B, -1, 1))); m = max(10, int(170 * om)); s = np.linspace(0, 1, m + 1)[:, None]
        k = min(om * .72, .9); hz = (2 * s ** 3 - 3 * s ** 2 + 1) * A + (s ** 3 - 2 * s ** 2 + s) * T[i] * k + (-2 * s ** 3 + 3 * s ** 2) * B + (s ** 3 - s ** 2) * T[i + 1] * k
        c = smooth(0, 1, s); far = min(1, om / .25)
        slow = 1 - far * smooth(0, .16, s[:, 0]) * smooth(0, .16, 1 - s[:, 0])                # 1 near the stops, 0 in flight
        slow = np.clip(slow + .22 * np.sin(s[:, 0] * om * 9 + i * 2.1) * np.sin(s[:, 0] * om * 3.7 + i) * far, 0, 1)      # a moving light is never perfectly even
        passes.append((hz, rgb[i] * (1 - c) + rgb[i + 1] * c, slow))
    out = []
    for Q, col, slow in passes:
        (w0, w1), (g0, g1) = (width, gain) if slow is not None else (stay[:1] * 2, stay[1:] * 2); slow = 1. if slow is None else slow
        Q = Q / np.linalg.norm(Q, axis=1, keepdims=True); z = Q @ g.f; slow = np.broadcast_to(slow, len(Q))
        out.append(dict(x=g.cx + g.R * (Q @ g.r), y=g.cy - g.R * (Q @ g.u), rgb=col, w=w0 + (w1 - w0) * slow,
                        a=(g0 + (g1 - g0) * slow) * smooth(-.02, .16, z)))
    return dict(passes=out)


class Film(Globe):
    """The globe, with a thread that adds light instead of painting over."""
    def _light(self, c, size, gain):
        q = super()._light(c, size, gain)
        if c.get('weight', 1) < 1: q['pool'] *= .3               # older years: small faint points, hardly any light on the ground
        return q

    def _ink(self, img, passes):
        film = np.zeros_like(img); prev = np.zeros(img.shape[:2], np.float32); joint = None
        for p in passes:
            A = np.zeros(img.shape[:2], np.float32); C = np.zeros_like(img); x, y, w, a = p['x'], p['y'], p['w'] / 2, p['a']
            for i in range(len(x) - 1):
                k = w[i] + 2; l, r = max(int(min(x[i], x[i + 1]) - k), 0), min(int(max(x[i], x[i + 1]) + k) + 1, self.w)
                t, b = max(int(min(y[i], y[i + 1]) - k), 0), min(int(max(y[i], y[i + 1]) + k) + 1, self.h)
                if l >= r or t >= b: continue
                yy, xx = np.mgrid[t:b, l:r].astype(np.float32); vx, vy = x[i + 1] - x[i], y[i + 1] - y[i]; L2 = max(vx * vx + vy * vy, 1e-9)
                s = np.clip(((xx + .5 - x[i]) * vx + (yy + .5 - y[i]) * vy) / L2, 0, 1); d = np.hypot(xx + .5 - x[i] - s * vx, yy + .5 - y[i] - s * vy)
                c = np.clip(w[i] - d + .5, 0, 1) * (a[i] + (a[i + 1] - a[i]) * s); more = c > A[t:b, l:r]
                A[t:b, l:r] = np.where(more, c, A[t:b, l:r]); C[t:b, l:r] = np.where(more[..., None], p['rgb'][i], C[t:b, l:r])
            add = A.copy()
            if joint is not None:                                 # where one pass hands over to the next, count the light once
                X, Y = int(joint[0]), int(joint[1]); q = np.s_[max(Y - 5, 0):Y + 6, max(X - 5, 0):X + 6]; add[q] = np.maximum(A[q] - prev[q], 0)
            film += C * add[..., None]; prev = A; joint = (x[-1], y[-1])
        # the film's shoulder: piled-up light gets brighter and a little paler, but keeps its colour
        top = np.maximum(film.max(-1, keepdims=True), 1e-6); lum = 1 - np.exp(-top * 1.75); hue = film / top; pale = .45 * smooth(1.1, 4.5, top)
        ink = (hue * (1 - pale) + pale) * lum; img[:] = img * (1 - np.clip(lum, 0, 1)) + ink


def far_from_home(c, km=160):
    h = next(q for q in cities() if q['home']); return math.acos(min(1, vec(c['lat'], c['lon']) @ vec(h['lat'], h['lon']))) > km * KM


def scene(fresh=False, cam=CAM, line=LINE, name='scene.npy', **look):
    f = os.path.join(OUT, name)
    if os.path.exists(f) and not fresh: return np.load(f)
    g = Film(1206, 2622, **cam); S = [s for t in trips_2026() for s in t['stops']]; now = {s['name'] for s in S}
    old = [dict(c, weight=line['old']) for c in cities(home=False) if c['name'] not in now and far_from_home(c)]
    px = g.render(old + S, thread=exposure(g, S, **line), **dict(dict(core=1.45, pool=3.4, low='#1B1D20', high='#303337'), **look))
    os.makedirs(OUT, exist_ok=True); np.save(f, px); return px


def main(out='/mnt/project-files/mockups/v2/06-recap.png', fresh=False):
    s = Screen(); s.blit(scene(fresh), 0, 0)
    text(s, '2026', 16, 738, size=80, width='expanded', weight='light', color=0xFF73767C)      # quiet: the trace is the subject
    text(s, '148 new places', 16, 768, size=17)
    Y0, Y1 = (2026, 1, 1), (2026, 12, 31)
    ticks = [(t_date((y, m, d), Y0, Y1), 2 + 12 * (n / 16) ** .8, T.hour_color(h)) for y, m, d, n, h in sample.TRIPS if y == 2026]
    time_line(s, 806, ticks=ticks, graduations=[t_date((2026, m, 1), Y0, Y1) for m in range(2, 12)],
              labels=[(0, 'January'), (t_date((2026, 12, 1), Y0, Y1), 'December')], mark=t_date(sample.TODAY, Y0, Y1))
    glass_button(s, 'x', 38); glass_button(s, 'export', 364)
    status_bar(s); home_indicator(s)
    s.save(out); return s


if __name__ == '__main__':
    a = [v for v in sys.argv[1:] if v != '--fresh']; main(*a, fresh='--fresh' in sys.argv)
