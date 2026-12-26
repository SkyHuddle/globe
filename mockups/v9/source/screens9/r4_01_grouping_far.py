"""Round 4, grouping, far: nearby markers merge into one badge with a number.  python3 /home/user/v2/screens9/r4_01_grouping_far.py [out.png]"""
import sys; sys.path.insert(0, '/home/user/v2')
import math
from kit import *
from kit import nav3
from kit.nav4 import add_button4
from scenes.globe4b import Globe, STATES
from scenes.world_data import cities, COUNTRIES
from screens.r3_01_map import CAMERA, HEIGHT, counts, marker

OUT = '/home/user/v2/out/v9/v3/round4/01-grouping-far.png'
MERGE = 26.                                                       # pt between places on screen
BAR_TOP = 784                                                     # pt; nothing is placed under the bar


def radius(n): return 12. if n < 10 else 14. if n < 30 else 16.


def place(members):
    """The member nearest the middle, so a badge always stands on a real visited city."""
    mx, my = (sum(m[i] for m in members) / len(members) for i in (0, 1))
    return min(members, key=lambda m: math.hypot(m[0] - mx, m[1] - my))[:2]


def disc(g):
    """What a cluster covers: centre and radius, outline included."""
    x, y = place(g); return (x, y - HEIGHT * .55, HEIGHT * .5) if len(g) == 1 else (x, y, radius(len(g)) + 1.2)


def cluster(pts, merge=MERGE, gap=1.5):
    G = [[p] for p in pts]
    while True:
        P = [place(g) for g in G]; D = [disc(g) for g in G]; best = None
        for i in range(len(G)):
            for j in range(i):
                d = math.hypot(P[i][0] - P[j][0], P[i][1] - P[j][1]); o = math.hypot(D[i][0] - D[j][0], D[i][1] - D[j][1]) - D[i][2] - D[j][2]
                if (d < merge or o < gap) and (best is None or d < best[0]): best = (d, i, j)
        if not best: return G
        _, i, j = best; G[j] += G.pop(i)


def badge(s, x, y, n):
    r = radius(n); c = s.c; size = 13.5 if n < 10 else 14 if n < 30 else 15
    c.drawOval(skia.Rect.MakeXYWH(x - r * .92, y - r * .72, r * 2.05, r * 2.0), paint(T.BLACK, .34, blur=2.6))
    c.drawCircle(x, y, r, paint(0xFF15120B)); c.drawCircle(x, y, r - 1.0, paint(T.WHITE))
    text(s, str(n), x, y + size * .355, size=size, weight='bold', color=0xFF15120B, align='center')


def draw(camera, out, merge=MERGE, before=None):
    g = Globe(1206, 2622, **camera); s = Screen(); s.blit(g.render([k for k, *_ in COUNTRIES], STATES), 0, 0)
    if before: before(s)
    pts = []
    for c in cities():
        x, y, vis, z = g.project(c['lat'], c['lon']); x /= 3; y /= 3
        if vis and 6 < x < 396 and 150 < y < BAR_TOP: pts.append((x, y, c['name']))
    G = sorted(cluster(pts, merge), key=lambda k: place(k)[1]); one = [k for k in G if len(k) == 1]; many = [k for k in G if len(k) > 1]
    for k in G:
        x, y = place(k)
        if len(k) == 1: marker(s, x, y)
        else: r = radius(len(k)) + 3; badge(s, min(max(x, r), 402 - r), y, len(k))
    s.changed()
    assert sum(map(len, G)) == len(pts)
    print(len(pts), 'cities;', len(many), 'groups', sum(map(len, many)), 'cities;', len(one), 'single')
    for k in many: print(len(k), [round(v) for v in place(k)], ', '.join(m[2] for m in k))
    print('single:', ', '.join(k[0][2] for k in one))
    counts(s); nav3.tab_bar3(s, 0); add_button4(s); nav3.report(); status_bar(s); home_indicator(s); print(s.save(out)); return s


if __name__ == '__main__':
    draw(CAMERA, sys.argv[1] if len(sys.argv) > 1 else OUT)
