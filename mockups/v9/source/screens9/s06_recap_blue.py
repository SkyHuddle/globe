"""06 recap on the blue planet: the last frame of the year film, at the instant 2026 ends.

    cd /home/user/v2 && python3 screens/s06_recap_blue.py [out.png]     # the scene is cached in out/s06b/, --fresh redraws it

The moment is midnight in Chicago on New Year's Eve (January 1, 2027, 06:00 UTC). The year is one unbroken line of light
through its 23 stops in date order; where the traveller stayed the line circles the place, more turns for more nights
(their size is drawn, not data). It never touches home. Older years are not in the picture: the shutter was only open for
2026, and without them no cluster of lights points at where the traveller lives. The path itself is s06_recap.exposure().
"""
import sys; sys.path.insert(0, '/home/user/v2')
import os
import numpy as np
from kit import *
from scenes.globe2 import smooth
from scenes.globe3 import Globe
from scenes.world_data import trips_2026
from screens.s06_recap import exposure, Film as DarkFilm, KM

OUT = '/home/user/v2/out/s06b'
WHEN = (2027, 1, 1, 6.0)
CAM = dict(cx=893, cy=1272, radius=985, lat0=6.5, lon0=-37, roll_deg=36)
LINE = dict(knot=135 * KM, width=(3.1, 4.4), gain=(.74, 2.3), stay=(2.4, .95))
YEAR = 0xFF8F9BB0             # a moonlit grey-blue: quiet, the trace is the subject
LOOK = dict(core=1.35, exposure=.82, night=2.35, moon=.5, land=.92)      # exposed for the night: the daylight is held back so it stays second


class Film(Globe):
    """The blue globe with the thread that adds light. Under it, only where the ground is light, a hairline of shade."""
    under = .5

    def _ink(self, img, passes):
        Y = img @ np.array([.2126, .7152, .0722], np.float32); shade = np.zeros(img.shape[:2], np.float32); k = self.w / 1206
        for p in passes:
            x, y, w, a = p['x'], p['y'], p['w'] / 2 + 1.5 * k, p['a']
            for i in range(len(x) - 1):
                m = w[i] + 2; l, r = max(int(min(x[i], x[i + 1]) - m), 0), min(int(max(x[i], x[i + 1]) + m) + 1, self.w)
                t, b = max(int(min(y[i], y[i + 1]) - m), 0), min(int(max(y[i], y[i + 1]) + m) + 1, self.h)
                if l >= r or t >= b: continue
                yy, xx = np.mgrid[t:b, l:r].astype(np.float32); vx, vy = x[i + 1] - x[i], y[i + 1] - y[i]; L2 = max(vx * vx + vy * vy, 1e-9)
                s = np.clip(((xx + .5 - x[i]) * vx + (yy + .5 - y[i]) * vy) / L2, 0, 1); d = np.hypot(xx + .5 - x[i] - s * vx, yy + .5 - y[i] - s * vy)
                shade[t:b, l:r] = np.maximum(shade[t:b, l:r], np.clip(w[i] - d + .5, 0, 1) * min(1, a[i]))
        img *= 1 - (shade * self.under * smooth(.015, .10, Y))[..., None]
        DarkFilm._ink(self, img, passes)


def scene(fresh=False, cam=CAM, line=LINE, name='scene.npy', k=1.0, **look):
    f = os.path.join(OUT, name)
    if os.path.exists(f) and not fresh: return np.load(f)
    c = dict(cam); [c.__setitem__(q, c[q] * k) for q in ('cx', 'cy', 'radius')]
    g = Film(int(1206 * k), int(2622 * k), when=WHEN, **c); S = [s for t in trips_2026() for s in t['stops']]
    e = exposure(g, S, **line)
    for p in e['passes']: p['w'] = p['w'] * k ** .7
    px = g.render(S, thread=e, **dict(LOOK, **look))
    os.makedirs(OUT, exist_ok=True); np.save(f, px); return px


def words(s, bare=False):
    c = dict(year=contrast_ratio(s, 16, 681, 206, 57, YEAR), places=contrast_ratio(s, 16, 754, 118, 18), months=contrast_ratio(s, 16, 812, 370, 14, T.TEXT_2))
    text(s, '2026', 16, 738, size=80, width='expanded', weight='light', color=YEAR)
    text(s, '148 new places', 16, 768, size=17)
    if bare: return c
    Y0, Y1 = (2026, 1, 1), (2026, 12, 31)
    ticks = [(t_date((y, m, d), Y0, Y1), 2 + 12 * (n / 16) ** .8, T.hour_color(h)) for y, m, d, n, h in sample.TRIPS if y == 2026]
    time_line(s, 806, ticks=ticks, graduations=[t_date((2026, m, 1), Y0, Y1) for m in range(2, 12)],
              labels=[(0, 'January'), (t_date((2026, 12, 1), Y0, Y1), 'December')], mark=1.0)      # the picture is the year's last instant
    glass_button(s, 'x', 38); glass_button(s, 'export', 364)
    status_bar(s); home_indicator(s); return c


def main(out='/mnt/project-files/mockups/v2/06-recap.png', fresh=False, px=None, bare=False):
    """bare: the picture as posted, without the interface."""
    s = Screen(); s.blit(scene(fresh) if px is None else px, 0, 0)
    c = words(s, bare); print({k: round(v, 1) for k, v in c.items()})
    s.save(out); return s


if __name__ == '__main__':
    a = [v for v in sys.argv[1:] if v != '--fresh']; main(*a, fresh='--fresh' in sys.argv)
