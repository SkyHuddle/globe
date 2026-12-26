"""Version 3, one second after adding Kyoto.  python3 /home/user/v2/screens9/v3_05_added.py [out.png]"""
import sys; sys.path.insert(0, '/home/user/v2')
import math
from screens.v3_add_common import *
from kit import nav3
from kit.nav3b import improved_add_button
import stickers

OUT = '/home/user/v2/out/v9/v3/05-added.png'
CAMERA = dict(cx=640, cy=1880, radius=1400, lat0=0, lon0=152, roll_deg=4)            # the Map screen's planet, turned to the Pacific side
SX, SY, SIZE, TILT = 208, 448, 168, -6


def main(out=OUT):
    s = Screen(); g, px = planet(CAMERA, gap=110, skip=[c['name'] for c in cities() if c['country'] == 'JPN' and c['name'] != 'Tokyo']); s.blit(px, 0, 0); c = s.c
    x, y = [v / 3 for v in g.project(*KYOTO)[:2]]; print('Kyoto at', round(x), round(y))
    c.drawLine(x, y + .8, SX, SY + .8, paint(T.BLACK, .35, stroke=2.4, blur=1.0)); c.drawLine(x, y, SX, SY, paint(T.WHITE, stroke=1.6))
    pin(c, x, y, 5.2, 1.0)
    # the thunk: three short strokes on either side, where the edge met the map
    for mid in (-38, 142):
        for k, L in ((-17, 10), (0, 16), (17, 10)):
            a = math.radians(mid + k); r0 = SIZE / 2 + 9; r1 = r0 + L
            c.drawLine(SX + r0 * math.cos(a), SY + r0 * math.sin(a), SX + r1 * math.cos(a), SY + r1 * math.sin(a), paint(T.WHITE, stroke=3.6))
    c.drawCircle(SX + 2, SY + 6, SIZE / 2 - 2, paint(0xFF03102C, .45, blur=5)); s.changed()
    stickers.draw(c, 'kyoto', SX, SY, SIZE, tilt_deg=TILT); s.changed()
    A = dict(size=34, width='semiexpanded', weight='bold', tracking_em=-.012); B = dict(size=19, weight='semibold')
    shade(s, SX, 586, 130, 44, .22)
    seen(s, 'Kyoto', SX - 60, 562, 120, 26); seen(s, 'Your 165th city', SX - 72, 600, 144, 16)
    text(s, 'Kyoto', SX, 587, align='center', **A); text(s, 'Your 165th city', SX, 614, align='center', **B)
    counts(s); nav3.tab_bar3(s, 0); improved_add_button(s); nav.report()
    status_bar(s); home_indicator(s); print(s.save(out))


if __name__ == '__main__':
    main(*sys.argv[1:])
