"""2: page 1, Overview. Countries, continents and states at once: three counts on one scale, the continents as a coloured wall of blocks, the states as a coral map."""
from w_passport_common import *
from p6_01_overview import EMPTY
import p3_states as ST
from passport.data import STATES
CNT = dict(SHARE); ROWS = [[('NA', 'North America'), ('SA', 'South America')], [('EU', 'Europe'), ('AF', 'Africa'), ('AS', 'Asia')], [(None, 'Oceania'), (None, 'Antarctica')]]
def blocks(s, y, h=44, g=6):
    """Every block is one continent with its number of countries; an outline is a continent still to come."""
    for row in ROWS:
        if not row[0][0]: h = 34                                    # still to come: lower and unfilled
        nat = [(22 if q else 0) + wide(t, 'caption', bool(q)) for q, t in row]; pad = (R - L - g * (len(row) - 1) - sum(nat)) / len(row); x = L
        for (q, t), n in zip(row, nat):
            w = n + pad; m = y + h / 2
            if q:
                s.c.drawPath(rrect(x, y, w, h, 12), paint(COL[q])); s.changed(); say(s, CNT[q], x + pad / 2 - 1, m + 7.3, 'row', INK); say(s, t, x + pad / 2 + 22, m + 5.4, 'caption', INK, strong=True)
            else: s.c.drawPath(rrect(x + .6, y + .6, w - 1.2, h - 1.2, 11.4), paint(EMPTY, stroke=1.2)); s.changed(); say(s, t, x + w / 2, m + 5.4, 'caption', SOFT, 'center')
            x += w + g
        y += h + g
    return y - g
def usmap(s, x1, y0, w):
    sh = ST.shapes(); a = np.concatenate([r for v in sh.values() for r in v]); lo, hi = a.min(0), a.max(0); k = w / (hi[0] - lo[0]); o = (x1 - w, y0)
    path = {c: ST.S.path_of([(r - lo) * k + o for r in v]) for c, v in sh.items()}; e = paint(EMPTY, stroke=.9); g = paint(CREAM, stroke=1.5)
    for p in (e, g): p.setStrokeJoin(skia.Paint.kRound_Join)
    for c, p in path.items(): s.c.drawPath(p, paint(CREAM))
    for c in STATES: s.c.save(); s.c.clipPath(path[c], True); s.c.drawPath(path[c], paint(COL['NA'])); s.c.drawPath(path[c], g); s.c.restore()
    for c, p in path.items():
        if c not in STATES: s.c.drawPath(p, e)
    s.changed(); return y0 + k * (hi[1] - lo[1])
s = page7(1)
of_line(s, 19, 'countries', BASE); y = BASE + 64; of_line(s, 5, 'of 7 continents', y); y = blocks(s, y + 17)
y += 23; hairline(s, L, R, y, 'paper'); y += 20
b = usmap(s, R, y, 200); m = (y + b) / 2 - 2; say(s, 23, L, m + 5, 'display', INK); say(s, 'of 50 states', L, m + 28, 'body', INK, strong=True)
y = b + 20; hairline(s, L, R, y, 'paper'); of_line(s, 164, 'cities', y + 52); print('map to', b, 'cities', y + 52)
end7(s, '02-overview.png')
