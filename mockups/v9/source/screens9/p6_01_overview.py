"""Booklet page 1 of 3, Overview: everything at a glance.  python3 /home/user/v2/screens9/p6_01_overview.py [out.png]
One poster (19 countries, one line each, one belt a continent), the seven continents, then states and cities beside a small US map.
Colour means continent everywhere on this page, so the visited states are all North America's coral."""
from p4_booklet_common import *
import p3_states as ST

OUT = '/home/user/v2/out/v9/v3/booklet3/01-page-overview.png'
LISTS = dict(NA=['United States', 'Canada', 'Mexico', 'Costa Rica', 'Bahamas'], SA=['Colombia', 'Peru', 'Brazil'],
             EU=['United Kingdom', 'France', 'Iceland', 'Italy', 'Spain', 'Portugal', 'Netherlands', 'Germany', 'Greece'], AF=['Morocco'], AS=['Japan'])
assert [(q, len(v)) for q, v in LISTS.items()] == SHARE and all(ISO3[n] for v in LISTS.values() for n in v)
SEVEN = [('NA', 'North', 'America'), ('SA', 'South', 'America'), ('EU', 'Europe'), ('AF', 'Africa'), ('AS', 'Asia'), (None, 'Oceania'), (None, 'Antarctica')]
EMPTY = 0xFF8A8475                                          # outline of what is not visited yet
U, AIR, EDGE = 14.0, 3.2, 1.6                                          # poster: a line a country, and the air above and below a continent's lines; EDGE more at the poster's top and bottom
NUM, LAB = lambda: font(25, 108, 800), lambda: font(12, 112.5, 750)

def caps(s, t, x, y, col=INK, align='l', track=.09):
    """Small bold caps, tracked."""
    f = LAB(); w = [f.measureText(ch) for ch in t]; k = track * 12; tot = sum(w) + k * (len(t) - 1); x = x - tot if align == 'r' else x
    for ch, a in zip(t, w): s.c.drawString(ch, x, y, f, paint(col)); x += a + k
    return tot

def identity(s, y):
    base = y + 23 * CAP; put(s, 'Skyler', L, base, font(23, 110, 800), INK, hang=.5); put(s, 'Chicago · traveling since 2014', R, base, font(14, 100, 600), SOFT, 'r')
    ratio('title', INK, CREAM); ratio('quiet text', SOFT, CREAM); return base

def poster(s, y):
    c = s.c; w, h = R - L, 19 * U + 10 * AIR + 2 * EDGE; c.save(); c.clipPath(rrect(L, y, w, h, 12), True); yy = y; cut, line0 = [], []
    for q, n in SHARE:
        a, b = EDGE * (q == 'NA'), EDGE * (q == 'AS'); d = n * U + 2 * AIR + a + b
        c.drawRect(skia.Rect.MakeLTRB(L, yy, R, yy + d + 1), paint(COL[q])); cut.append(yy); line0.append(yy + a + AIR); yy += d
    c.restore(); pad = 14; nw = 172; xs = L + pad + nw + 20
    f = size_to('19', nw, 75, 800); b = ink_bounds('19', f); f2 = size_to('countries', nw, 105, 750); b2 = ink_bounds('countries', f2)
    base = cut[3] - 12; top = y + 15; put(s, 'countries', L + pad, base, f2, INK); put(s, '19', L + pad, top - b.top(), f, INK)
    print('19:', f.getSize(), 'h', b.height(), 'air to word', base + b2.top() - top - b.height(), 'word', f2.getSize())
    fn = font(12.5, 100, 650)
    for (q, n), y0 in zip(SHARE, line0):
        for i, t in enumerate(LISTS[q]): put(s, t, xs, y0 + (i + .5) * U + 12.5 * CAP / 2, fn, INK)
        ratio('ink on ' + q, INK, COL[q])
    return y + h

def headline(s, x, y, n, of, lab):
    """Section number, quiet 'of', caps label: one baseline."""
    f = NUM(); w = put(s, n, x, y, f, INK, hang=.4); x += w + 5
    if of: x += put(s, of, x, y, font(16, 105, 700), INK) + 8
    else: x += 3
    caps(s, lab, x, y)

def continents(s, y):
    base = y + 25 * CAP; headline(s, L, base, '5', 'of 7', 'CONTINENTS'); g = 6; w = (R - L - 6 * g) / 7; y = base + 11; h = 23; cnt = dict(SHARE)
    for i, (q, *t) in enumerate(SEVEN):
        x = L + i * (w + g); cx = x + w / 2
        if q: s.c.drawPath(rrect(x, y, w, h, 7), paint(COL[q]))
        else: s.c.drawPath(rrect(x + .6, y + .6, w - 1.2, h - 1.2, 6.4), paint(EMPTY, stroke=1.2))
        if q: put(s, str(cnt[q]), cx, y + h / 2 + 15 * CAP / 2, font(15, 105, 800), INK, 'c')
        for k, l in enumerate(t): put(s, l, cx, y + h + 14 + 13 * k, font(12, 75 if l == 'Antarctica' else 80, 600), INK if q else SOFT, 'c')
    ratio('empty outline', EMPTY, CREAM); return y + h + 14 + 13

def usmap(s, x1, y1, w):
    """The real shapes of p3_states, no codes. Right and bottom edges on x1, y1."""
    sh = ST.shapes(); a = np.concatenate([r for v in sh.values() for r in v]); lo, hi = a.min(0), a.max(0); k = w / (hi[0] - lo[0]); h = k * (hi[1] - lo[1]); o = (x1 - w, y1 - h)
    path = {c: ST.S.path_of([(r - lo) * k + o for r in v]) for c, v in sh.items()}; e = paint(EMPTY, stroke=.8); g = paint(CREAM, stroke=1.3)
    for p in (e, g): p.setStrokeJoin(skia.Paint.kRound_Join)
    for c in STATES:                                                                   # each visited state stops .6 short of its border: page-colour gaps
        s.c.save(); s.c.clipPath(path[c], True); s.c.drawPath(path[c], paint(COL['NA'])); s.c.drawPath(path[c], g); s.c.restore()
    for c, p in path.items():
        if c not in STATES: s.c.drawPath(p, e)                                          # closed outlines, never bitten by a neighbour
    ratio('coral on page', COL['NA'], CREAM); ratio('rule', T.mix(CREAM, INK, .3), CREAM); print('map', w, h, 'from', o); return h

def main(out=OUT):
    s = new_screen(); x0, y0, x1, y1 = page_frame(s, 1, 'Countries', total=3)
    y = identity(s, y0); y = poster(s, y + 12); print('poster to', y); y = continents(s, y + 15); print('continents to', y)
    usmap(s, x1, y1, 142)
    top = y + 17; b = top + 25 * CAP; m = (b + y1 - 25 * CAP) / 2; headline(s, L, b, '23', 'of 50', 'STATES'); headline(s, L, y1, '164', '', 'CITIES')
    s.c.drawRect(skia.Rect.MakeXYWH(L, m - .5, 138, 1), paint(T.mix(CREAM, INK, .3)))
    finish(s, out)

if __name__ == '__main__': main(*sys.argv[1:])
