"""2: page 1, Overview. Three counts on one scale, one line each. The continents are the cover's globe unrolled: one bar, each colour as long as
its number of countries, and a plain key under it. Facts, not buttons. The states are a coral map."""
from y_passport_common import *
from p6_01_overview import EMPTY
import p3_states as ST
from passport.data import STATES
NAME = dict(NA='North America', SA='South America', EU='Europe', AF='Africa', AS='Asia', OC='Oceania', AN='Antarctica')
KEY = (('NA', 'SA', 'EU', 'AF'), ('AS', 'OC', 'AN'))
def band(s, y, share, h=24, g=2.5):
    s.c.save(); s.c.clipPath(rrect(L, y, R - L, h, 8), True); u = (R - L - g * (len(share) - 1)) / sum(n for _, n in share); x = L
    for q, n in share: s.c.drawRect(skia.Rect.MakeXYWH(x, y, n * u, h), paint(COL[q])); x += n * u + g
    s.c.restore(); s.changed(); return y + h
def key(s, y, share, pitch=23, gap=26):
    n = dict(share); w = (R - L - gap) / 2
    for i, col in enumerate(KEY):
        x = L + i * (w + gap)
        for k, q in enumerate(col):
            b = y + k * pitch; m = b - 5.4
            if q in n: s.c.drawCircle(x + 6, m, 6, paint(COL[q])); s.changed(); say(s, NAME[q], x + 20, b, 'caption', INK); say(s, n[q], x + w, b, 'caption', INK, 'right', strong=True)
            else: s.c.drawCircle(x + 6, m, 5.4, paint(EMPTY, stroke=1.2)); s.changed(); say(s, NAME[q], x + 20, b, 'caption', SOFT)
    return y + 3 * pitch
def usmap(s, x0, y0, w):
    sh = ST.shapes(); a = np.concatenate([r for v in sh.values() for r in v]); lo, hi = a.min(0), a.max(0); k = w / (hi[0] - lo[0]); o = (x0, y0)
    path = {c: ST.S.path_of([(r - lo) * k + o for r in v]) for c, v in sh.items()}; e = paint(EMPTY, stroke=.9); g = paint(CREAM, stroke=1.5)
    for p in (e, g): p.setStrokeJoin(skia.Paint.kRound_Join)
    for c, p in path.items(): s.c.drawPath(p, paint(CREAM))
    for c in STATES: s.c.save(); s.c.clipPath(path[c], True); s.c.drawPath(path[c], paint(COL['NA'])); s.c.drawPath(path[c], g); s.c.restore()
    for c, p in path.items():
        if c not in STATES: s.c.drawPath(p, e)
    s.changed(); return y0 + k * (hi[1] - lo[1])
def overview(countries=19, cities=164, share=SHARE):
    s = page7(1); y = BASE; of_line(s, countries, 'countries', y); y += 50; of_line(s, cities, 'cities', y)
    y += 18; hairline(s, L, R, y, 'paper'); y += 48; of_line(s, len(share), 'of 7 continents', y); y = band(s, y + 14, share); y = key(s, y + 23, share)
    y += 17; hairline(s, L, R, y, 'paper'); y += 48; of_line(s, len(STATES), 'of 50 states', y); w = 222; b = usmap(s, (L + R - w) / 2, y + 17, w); print('map', y + 17, b, 'page foot', PY0 + PH); return s
if __name__ == '__main__': end7(overview(), '02-overview.png')
