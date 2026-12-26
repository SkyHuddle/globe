"""Round 2, the Map tab: title, three centred counts, pins only, glass add button.  python3 /home/user/v2/screens9/r2_01_map.py [out.png]"""
import sys; sys.path.insert(0, '/home/user/v2')
from kit import *
from kit import nav3
from kit.nav4 import add_button4
from passport.util import font, ink_bounds, CAP
from scenes.world_data import cities
from screens import v3_01_map_refined as m

OUT = '/home/user/v2/out/v9/v3/round2/01-map.png'
m.PINS = [p for p in m.PINS if p != 'Lima'] + [i[1] for i in m.STICKERS]          # Lima would sit half under the add button
CAMERA = dict(m.CAMERA, cy=1602 + 84)                             # the globe sits 28 pt lower than before
COUNTS = (('19', 'countries'), ('23', 'states'), ('164', 'cities'))


def title(s, word='Map'):
    f = font(34, 112.5, 700); b = ink_bounds(word, f)             # as on Places
    s.c.drawString(word, 16 - b.left(), 82 + 34 * CAP / 2, f, paint(T.WHITE))


def counts(s, step=116):
    for i, (n, word) in enumerate(COUNTS):
        x = 201 + (i - 1) * step
        text(s, n, x, 150, size=44, width='semiexpanded', weight='bold', tracking_em=-.025, align='center')
        text(s, word, x, 170, size=16, width='semiexpanded', weight='semibold', tracking_em=-.005, align='center')


def main(out=OUT):
    print('cities in data:', len(cities()))
    s = Screen(); g, px = m.base(camera=CAMERA, items=[]); s.blit(px, 0, 0)
    title(s); counts(s)
    nav3.tab_bar3(s, 0); add_button4(s); nav3.report()
    status_bar(s); home_indicator(s); print(s.save(out)); return s


if __name__ == '__main__':
    main(*sys.argv[1:])
