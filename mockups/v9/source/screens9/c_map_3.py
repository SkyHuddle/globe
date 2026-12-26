"""Concept: flip to the poster. The seven continents cut out of the same border data, each in its own equal-area projection, arranged to fill a tall screen."""
from c_map_common import *
from scenes.globe2 import _topo, _polys
from scenes.globe4 import _FIPS
from passport.util import ISO, CONT
BG = 0xFF0B0C0E
REST = {k: T.mix(BG, v, .115) for k, v in dict(COL, AN=0xFFDDEBFF).items()}
AF = '716 894 800 788 768 834 748 728 729 710 706 694 690 686 678 646 566 562 516 508 504 732 480 478 466 454 450 434 430 426 404 624 324 288 270 266 231 232 226 818 262 384 180 178 174 148 140 132 120 108 854 072 204 024 012 654'.split()
AS = '887 704 860 784 795 792 626 764 762 158 760 144 410 702 682 634 608 586 512 408 524 496 462 458 422 418 417 414 398 400 392 376 275 368 364 360 356 268 196 156 446 344 116 104 096 064 050 048 031 051 004'.split()
SA = '862 858 740 604 600 328 238 218 170 152 076 068 032 780'.split()
OC = '548 090 598 554 540 242 036'.split()
NA = '630 796 662 670 659 591 558 484 388 340 332 320 308 304 222 214 212 192 188 124 084 052 044 028 136 060 534 850'.split()
# centre lon, lat of the projection; scale in pt a radian; where the centre lands on the page
PAGE = dict(NA=(-97, 47, 178, 119, 254), EU=(17, 54, 268, 309, 216), SA=(-60, -22, 160, 112, 482), AF=(17, 2, 150, 306, 462),
            AS=(92, 32, 116, 110, 700), OC=(143, -24, 136, 318, 640), AN=(0, -90, 58, 256, 757))
VIS = {ISO[k] for k, *_ in COUNTRIES}


def clip_lon(r, lon, east):
    """Cut a ring along a meridian (for Russia at the Urals)."""
    out = []; ins = lambda p: (p[0] >= lon) == east
    for a, b in zip(r, np.roll(r, -1, 0)):
        if ins(a): out.append(a)
        if ins(a) != ins(b): out.append(a + (b - a) * ((lon - a[0]) / (b[0] - a[0])))
    return np.array(out)


def laea(r, k):
    l0, p0, S, X, Y = PAGE[k]; l, p = np.radians(r[:, 0] - l0), np.radians(r[:, 1]); p0 = np.radians(p0)
    q = np.sqrt(2 / np.maximum(1 + np.sin(p0) * np.sin(p) + np.cos(p0) * np.cos(p) * np.cos(l), 1e-3))
    return np.stack([X + S * q * np.cos(p) * np.sin(l), Y - S * q * (np.cos(p0) * np.sin(p) - np.sin(p0) * np.cos(p) * np.cos(l))], 1)


def keep(k, m, i):
    lon, lat = m
    if k == 'EU': return -26 < lon < 70 and 34 < lat < 72 and not (lat > 70 and lon < 0)
    if k == 'NA': return lon < -10 and lat > 6 and not (lat < 25 and lon < -130)
    if k == 'SA': return lon > -83 and lat > -57
    if k == 'AF': return -20 < lon < 58 and -36 < lat < 40
    if k == 'OC': return 110 < lon < 180.5 and lat > -48
    if k == 'AS': return lon > 25 or lon < -160
    return True


def pieces():
    d, arcs = _topo('world-atlas/countries-50m.json'); out = []
    ring = lambda r, arcs: np.concatenate([arcs[i] if i >= 0 else arcs[~i][::-1] for i in r])
    for q in d['objects']['countries']['geometries']:
        i, name = q.get('id'), q['properties']['name']
        if i == '840' or i in ('334', '260', '239'): continue
        ks = ['EU', 'AS'] if i == '643' else ['AF' if i in AF or name == 'Somaliland' else 'AS' if i in AS or name in ('N. Cyprus', 'Siachen Glacier') else 'SA' if i in SA else 'OC' if i in OC else 'NA' if i in NA else 'AN' if i == '010' else 'EU']
        for poly in _polys(q):
            rs = [ring(r, arcs) for r in poly]; m = rs[0].mean(0)
            for k in ks:
                if i == '643':
                    R = [clip_lon(r, 60, k == 'AS' ) for r in rs if len(r)] if rs[0][:, 0].min() > -100 else (rs if k == 'AS' else [])
                    R = [r for r in R if len(r) > 2]
                    if k == 'EU' and R and R[0].mean(0)[1] > 69.5: R = []
                else: R = rs if keep(k, m, i) else []
                if R: out.append((k, i in VIS, R))
    d, arcs = _topo('us-atlas/states-10m.json'); back = {v: k for k, v in _FIPS.items()}
    for q in d['objects']['states']['geometries']:
        code = back.get(q.get('id'))
        if not code or code == 'HI': continue
        for poly in _polys(q):
            if ring(poly[0], arcs)[:, 0].mean() < 0: out.append(('NA', code in STATES, [ring(r, arcs) for r in poly]))
    return out


def shape(k, R):
    p = skia.Path(); p.setFillType(skia.PathFillType.kEvenOdd)
    for r in R: p.addPoly([skia.Point(float(a), float(b)) for a, b in laea(r, k)], True)
    return p


def label(s, x, y, n, word, k, align='left'):
    if n:
        text(s, str(n), x, y, size=40, width='semiexpanded', weight='bold', tracking_em=-.03, color=COL[k], align=align)
        text(s, word, x, y + 17, size=14, width='semiexpanded', weight='bold', color=T.WHITE, align=align)
    else: text(s, word, x, y, size=14, width='semiexpanded', weight='bold', color=0xFFA4A8B0, align=align)


def main(out=OUT + '03-flip-to-poster.png'):
    s = Screen(bg=BG); c = s.c; P = [(k, v, shape(k, R)) for k, v, R in pieces()]
    for v in (False, True):
        for k, on, p in P:
            if on != v: continue
            b = p.getBounds()
            if not on and max(b.width(), b.height()) < 1.6: continue
            c.drawPath(p, paint(COL[k] if on else REST[k]))
            if max(b.width(), b.height()) > 5: c.drawPath(p, paint(BG, stroke=.8 if on else .55))
            elif on: c.drawPath(p, paint(COL[k], stroke=1.2))
    counts(s, (19, 23, 164))
    for a in LABELS: label(s, *a)
    s.changed(); nav3.tab_bar3(s, 0); add_button4(s); nav.nav_button(s, 'globe-hemisphere-west', 350, 757, 46); nav.report()
    status_bar(s); home_indicator(s); print(s.save(out))


LABELS = ((20, 348, 5, 'North America', 'NA'), (384, 335, 9, 'Europe', 'EU', 'right'), (138, 560, 3, 'South America', 'SA'), (222, 487, 1, 'Africa', 'AF'),
          (206, 640, 1, 'Asia', 'AS'), (384, 716, 0, 'Oceania', 'OC', 'right'), (256, 716, 0, 'Antarctica', 'AN', 'center'))
if __name__ == '__main__': main()
