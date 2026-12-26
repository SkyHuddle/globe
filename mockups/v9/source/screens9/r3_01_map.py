"""Round 3, the Map tab: no title, counts under the status bar, teardrop markers.  python3 /home/user/v2/screens9/r3_01_map.py [out.png]"""
import sys; sys.path.insert(0, '/home/user/v2')
from kit import *
from kit import nav3
from kit.nav4 import add_button4
from scenes.globe4b import Globe, STATES
from scenes.world_data import cities, COUNTRIES
from screens import v3_01_map_refined as m
from screens.r2_04_zoom_country import pin_big

OUT = '/home/user/v2/out/v9/v3/round3/01-map.png'
NAMES = set(m.PINS) | {i[1] for i in m.STICKERS}                  # every pin of the dots version, plus Lima
GROW = 12                                                         # px; the globe's top moves up 52 pt with the counts
CAMERA = dict(m.CAMERA, radius=1112 + GROW, cy=1602 + 84 - 156 + GROW)
COUNTS = (('19', 'countries'), ('23', 'states'), ('164', 'cities'))
HEIGHT = 14.                                                      # pt, outline included


def counts(s, y=98, step=116):
    for i, (n, word) in enumerate(COUNTS):
        x = 201 + (i - 1) * step
        text(s, n, x, y, size=44, width='semiexpanded', weight='bold', tracking_em=-.025, align='center')
        text(s, word, x, y + 20, size=16, width='semiexpanded', weight='semibold', tracking_em=-.005, align='center')


def marker(s, x, y, h=HEIGHT, r=7.2):
    """pin_big from the zoomed views, scaled whole so outline and dot keep their proportions; tip at x, y"""
    k = h / (r * 3.05 + 1.6); c = s.c
    c.drawOval(skia.Rect.MakeXYWH(x - h * .30, y - h * .52, h * .74, h * .58), paint(T.BLACK, .30, blur=2.2))   # soft lift, down and right
    c.save(); c.translate(x, y); c.scale(k, k); pin_big(s, 0, 0, r=r); c.restore()


def main(out=OUT, h=HEIGHT):
    h = float(h); g = Globe(1206, 2622, **CAMERA); s = Screen(); s.blit(g.render([k for k, *_ in COUNTRIES], STATES), 0, 0)
    P = []
    for c in cities():
        if c['name'] in NAMES:
            x, y, vis, z = g.project(c['lat'], c['lon'])
            if vis: P.append((y / 3, x / 3, c['name']))
    P.sort()
    for y, x, _ in P: marker(s, x, y, h)
    s.changed()
    print(len(P), 'markers; missing:', NAMES - {p[2] for p in P}); print([(n, round(x), round(y)) for y, x, n in P])
    w = h * .66
    print('overlaps', [(a[2], b[2]) for i, a in enumerate(P) for b in P[i + 1:] if abs(a[1] - b[1]) < w and abs(a[0] - b[0]) < h])
    counts(s); nav3.tab_bar3(s, 0); add_button4(s); nav3.report()
    status_bar(s); home_indicator(s); print(s.save(out)); return s


if __name__ == '__main__':
    main(*sys.argv[1:])
