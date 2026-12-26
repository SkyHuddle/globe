"""Navigation screen 01, World: the daylight Atlantic, last year's Lisbon, and the bar that reaches everything else.
cd /home/user/v2 && python3 screens/nav01_world.py [out.png]"""
import sys; sys.path.insert(0, '/home/user/v2')
from kit import *
from kit import nav
from scenes.globe3 import Globe
from scenes.world_data import cities, stops
from screens.s02_world_blue import LOOK, WHEN, SOFT, lisbon, calm_sunrise

# Same moment as before (9:41 AM in Chicago); the planet is turned south and set lower, so most of the view is lit sea.
CAMERA = dict(cx=590, cy=2010, radius=1540, lat0=26.5, lon0=-37.6, roll_deg=10)


def main(out='/mnt/project-files/mockups/v2/navigation/nav-01-world.png', camera=CAMERA, height=672, offset=(-546, 592), caption=(16, 656), more=False):
    s = Screen(); g = Globe(1206, 2622, **camera, when=WHEN); by = {c['name']: c for c in cities()}
    s.blit(calm_sunrise(g.render(cities(), stops(), **LOOK)), 0, 0)
    at = by['Lisbon']['lat'], by['Lisbon']['lon']; print('Lisbon at', [round(v / 3) for v in g.project(*at)[:2]])

    s.c.save(); s.c.scale(1 / 3, 1 / 3)                                        # the print is placed in pixels
    box = g.standing_print(s.c, lisbon(), *at, height, offset=offset, side=1)
    s.c.restore(); s.changed(); print('print, pt', [round(v / 3) for v in box])

    # the doorway to today's memory, on open sea beside the print
    x, y = caption; m = lambda *a: round(contrast_ratio(s, *a), 1)
    print('ago', m(x, y - 12, 134, 15, SOFT), 'city', m(x, y + 10, 132, 30), 'time', m(x, y + 49, 74, 16), 'countries', m(16, 74, 120, 18), 'clock', m(40, 22, 60, 18))
    text(s, 'One year ago today', x, y, size=15, color=SOFT)
    text(s, 'Lisbon', x + .5, y + 38, size=40, width='semiexpanded', weight='semibold', tracking_em=-.012)
    w = text(s, '5:42 PM', x, y + 64, size=20, width='condensed', weight='medium')
    icon(s, 'caret-right', x + w + 9, y + 57.4, 13, SOFT, weight='bold')

    text(s, '19 countries', T.MARGIN, 90, size=17, weight='semibold')
    if more:
        nav.years_capsule(s, right=386 - 52); nav.nav_button(s, 'dots-three', 364)
    else:
        nav.years_capsule(s)
    nav.tab_bar5(s, 0); nav.report()
    status_bar(s); home_indicator(s)
    print(s.save(out))


if __name__ == '__main__':
    main(*sys.argv[1:])
