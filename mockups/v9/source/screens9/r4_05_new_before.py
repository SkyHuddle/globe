"""Round 4, the payoff, a moment before: Sydney just dropped, Australia still plain land.  python3 /home/user/v2/screens9/r4_05_new_before.py [out.png]"""
import sys; sys.path.insert(0, '/home/user/v2')
from kit import *
from kit import nav, nav3
from kit.nav4 import add_button4
from kit.text import measure
from scenes.globe4b import Globe, STATES
from scenes.world_data import cities, COUNTRIES
from screens.r3_01_map import marker, HEIGHT

OUT = '/home/user/v2/out/v9/v3/round4/05-new-country-before.png'
CAMERA = dict(cx=603, cy=1420, radius=1004, lat0=-18, lon0=134, roll_deg=0)
SYDNEY = (-33.87, 151.21)
VISITED = [k for k, *_ in COUNTRIES]


def counts(s, values, y=98, step=116):
    """The base's row; each value is (number, word, colour)."""
    for i, (n, word, col) in enumerate(values):
        x = 201 + (i - 1) * step
        text(s, n, x, y, size=44, width='semiexpanded', weight='bold', tracking_em=-.025, align='center', color=col)
        text(s, word, x, y + 20, size=16, width='semiexpanded', weight='semibold', tracking_em=-.005, align='center')


def markers(s, g, sydney=HEIGHT):
    P = []
    for c in cities():
        x, y, vis, z = g.project(c['lat'], c['lon'])
        if vis and c['name'] == 'Tokyo': P.append((y / 3, x / 3, c['name']))          # one marker for Japan: the others would stack at the edge
    for y, x, n in sorted(P): marker(s, x, y)
    print([(n, round(x), round(y)) for y, x, n in P])
    x, y, *_ = g.project(*SYDNEY); marker(s, x / 3, y / 3, sydney); s.changed(); return x / 3, y / 3


def chrome(s):
    nav3.tab_bar3(s, 0); add_button4(s); status_bar(s); home_indicator(s)


def main(out=OUT):
    g = Globe(1206, 2622, **CAMERA); s = Screen(); s.blit(g.render(VISITED, STATES), 0, 0)
    big = 25; x, y = (v / 3 for v in g.project(*SYDNEY)[:2])
    w = measure('Sydney', size=15, weight='semibold') + 24; ty = y - big - 7 - 30
    nav.dark_glass(s, x - w / 2, ty, w, 30, tint=.5); text(s, 'Sydney', x, ty + 20.3, size=15, weight='semibold', align='center')
    markers(s, g, big)                                            # after the tag, so its shadow does not grey the marker
    counts(s, [('19', 'countries', T.WHITE), ('23', 'states', T.WHITE), ('164', 'cities', T.WHITE)])
    chrome(s); print(s.save(out))


if __name__ == '__main__': main(*sys.argv[1:])
