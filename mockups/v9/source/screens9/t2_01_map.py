"""Two tabs, the Map tab: r3_01_map's drawing with Map and Passport in the bar and a list button.
python3 /home/user/v2/screens9/t2_01_map.py [out.png]"""
import sys; sys.path.insert(0, '/home/user/v2')
from kit import *
from kit import nav5
from kit.nav4 import add_button4
from scenes.globe4b import Globe, STATES
from scenes.world_data import cities, COUNTRIES
from screens.r3_01_map import CAMERA, NAMES, HEIGHT, counts, marker

OUT = '/home/user/v2/out/v9/v3/tabs2/01-map-two-tabs.png'


def map_scene():
    g = Globe(1206, 2622, **CAMERA); s = Screen(); s.blit(g.render([k for k, *_ in COUNTRIES], STATES), 0, 0); P = []
    for c in cities():
        if c['name'] in NAMES:
            x, y, vis, z = g.project(c['lat'], c['lon'])
            if vis: P.append((y / 3, x / 3, c['name']))
    for y, x, _ in sorted(P): marker(s, x, y, HEIGHT)
    s.changed(); counts(s); return s


def main(out=OUT, bar=nav5.BAR2, at=nav5.LIST):
    s = map_scene(); nav5.tab_bar2(s, 0, bar); nav5.list_button(s, *at); add_button4(s); nav5.report()
    status_bar(s); home_indicator(s); print(s.save(out)); return s


if __name__ == '__main__': main(*sys.argv[1:])
