"""Version 3, the Map screen.  python3 /home/user/v2/screens9/v3_01_map.py [out.png] [stacked|side]"""
import sys; sys.path.insert(0, '/home/user/v2')
import numpy as np
from kit import *
from kit import nav3
from scenes.globe4 import Globe, MAP, STATES, pick_pins
from scenes.world_data import cities, city, COUNTRIES

OUT = '/home/user/v2/out/v9/v3/01-map.png'


def counts(s, how='side'):
    """19 countries, 23 states. Tappable: they open the Passport tab."""
    n = dict(size=48, width='semiexpanded', weight='bold', tracking_em=-.02)
    if how == 'stacked':
        w = max(measure(v, **n) for v in ('19', '23'))
        for v, word, y in (('19', 'countries', 105), ('23', 'states', 152)):
            text(s, v, 20, y, **n); ww = text(s, word, 20 + w + 9, y, size=20, width='semiexpanded', weight='semibold')
            icon(s, 'caret-right', 20 + w + 9 + ww + 12, y - 5.6, 12, T.rgba(T.WHITE, .60))
            print(word, 'contrast', round(contrast_ratio(s, 20 + w + 9 + ww + 24, y - 34, 4, 34), 1))
    else:
        x = 20
        for v, word in (('19', 'countries'), ('23', 'states')):
            a = text(s, v, x, 108, **n); b = text(s, word, x + 1, 131, size=17, width='semiexpanded', weight='semibold')
            print(word, 'contrast', round(contrast_ratio(s, x + max(a, b) + 4, 72, 5, 62), 1))
            x += max(a, b) + 30
        icon(s, 'caret-right', x - 30 + 12, 125.6, 12, T.rgba(T.WHITE, .70))              # one chevron: both open the Passport


def main(out=OUT, how='side'):
    s = Screen(); g = Globe(1206, 2622, **MAP)
    pins = pick_pins(g, cities(), keep=('Chicago', 'Lisbon', 'New York')); print(len(pins), 'pins in view')
    s.blit(g.render([k for k, *_ in COUNTRIES], STATES, pins, selected='Lisbon'), 0, 0)
    x, y, *_ = g.project(city('Lisbon')['lat'], city('Lisbon')['lon']); x, y = x / 3 - 17, y / 3 + 5
    shade(s, x - 28, y + 6, 62, 30, .26)
    print('Lisbon', round(contrast_ratio(s, x - 58, y - 8, 58, 14), 1), '38 places', round(contrast_ratio(s, x - 58, y + 8, 58, 14, T.rgba(T.WHITE, .92)), 1))
    text(s, 'Lisbon', x, y + 4, size=18, width='semiexpanded', weight='bold', align='right')
    text(s, '38 places', x, y + 21, size=14, weight='medium', color=T.rgba(T.WHITE, .92), align='right')
    counts(s, how)
    nav3.tab_bar3(s, 0); nav3.add_button(s); nav3.report()
    status_bar(s); home_indicator(s); print(s.save(out))


if __name__ == '__main__':
    main(*sys.argv[1:])
