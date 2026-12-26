"""Version 3, add a place by typing.  python3 /home/user/v2/screens9/v3_03_add_type.py [out.png]"""
import sys; sys.path.insert(0, '/home/user/v2')
from screens.v3_add_common import *

OUT = '/home/user/v2/out/v9/v3/03-add-type.png'
CAMERA = dict(cx=640, cy=1302, radius=1112, lat0=32.5, lon0=-72, roll_deg=34.5)      # the Map screen's planet, eased up above the sheet
TOP = 120; X0, X1 = 20, 382; TX = 42                       # sheet top; block edges (12 in from the sheet); one left edge for every name
RESULTS = [('Kyotanabe', 'Japan', 'AS'), ('Kyotango', 'Japan', 'AS'), ('Kyogle', 'Australia', 'OC')]


def main(out=OUT):
    s = Screen(); g, px = planet(CAMERA, only=()); s.blit(px, 0, 0)
    s.c.drawRect(skia.Rect.MakeWH(402, 874), paint(T.BLACK, .24)); s.changed()
    nav.dark_glass(s, 8, TOP, 386, 746, rt=36, rb=54, blur=24, tint=.46, shadow=.40)
    s.c.drawPath(capsule(201 - 18, TOP + 7, 36, 5), paint(T.WHITE, .42))

    # search field: a darker well in the sheet
    y = TOP + 26; s.c.drawPath(capsule(X0, y, X1 - X0, 48), paint(T.BLACK, .40)); s.changed(); cy = y + 24
    icon(s, 'magnifying-glass', TX + 8, cy, 20, T.rgba(T.WHITE, .80))
    seen(s, 'Kyo', TX + 28, cy - 7, 34, 14); w = text(s, 'Kyo', TX + 28, cy + 6.6, size=19, weight='medium', optical=False)
    s.c.drawPath(capsule(TX + 28 + w + 2.5, cy - 11.5, 2, 23), paint(hexc('#FFC53D')))
    s.c.drawCircle(X1 - 24, cy, 9.5, paint(T.WHITE, .62)); icon(s, 'x', X1 - 24, cy, 9.5, 0xFF14161B)

    # first result: the whole row in its continent's colour
    y += 48 + 12; h = 104; col = hexc(CONTINENT['AS'])
    s.c.drawPath(rrect(X0, y, X1 - X0, h, 24), paint(col)); s.changed()
    seen(s, 'Kyoto', TX, y + 30, 90, 24, INK); seen(s, 'Japan', TX, y + 65, 44, 14, INK)
    text(s, 'Kyoto', TX, y + 54, size=36, width='semiexpanded', weight='bold', color=INK, tracking_em=-.012)
    text(s, 'Japan', TX, y + 79, size=17, weight='medium', color=INK)
    p = paint(INK, stroke=3.3); q = 10.6; c = X1 - 36, y + h / 2
    s.c.drawLine(c[0] - q, c[1], c[0] + q, c[1], p); s.c.drawLine(c[0], c[1] - q, c[0], c[1] + q, p)
    y += h + 8

    # the rest: name, country, and a bar in the continent's colour
    for i, (name, where, cont) in enumerate(RESULTS):
        h = 76; s.c.drawPath(capsule(X0, y + 15, 6, h - 30), paint(hexc(CONTINENT[cont])))
        seen(s, name, TX, y + 21, 110, 16); seen(s, where, TX, y + 47, 60, 12, T.rgba(T.WHITE, .80))
        text(s, name, TX, y + 36, size=22, width='semiexpanded', weight='semibold')
        text(s, where, TX, y + 58, size=15, color=T.rgba(T.WHITE, .80))
        if i < 2: s.c.drawRect(skia.Rect.MakeXYWH(TX, y + h, X1 - TX, 1 / 3), paint(T.WHITE, .20))
        y += h
    # the other two ways in, at the foot of the sheet where the thumb is
    y = 698; s.c.drawRect(skia.Rect.MakeXYWH(X0, y, X1 - X0, 1 / 3), paint(T.WHITE, .32)); y += 12
    for name, ic in (('Drop a pin on the map', 'map-pin'), ('Add from your photos', 'images')):
        cy = y + 31; icon(s, ic, TX + 11, cy, 24, T.WHITE, weight='fill')
        seen(s, name, TX + 38, cy - 7, 160, 14); text(s, name, TX + 38, cy + 6, size=17, weight='medium')
        icon(s, 'caret-right', X1 - 16, cy, 13, T.rgba(T.WHITE, .60)); y += 62
    print('content ends at', y); nav.report(); status_bar(s); home_indicator(s); print(s.save(out))


if __name__ == '__main__':
    main(*sys.argv[1:])
