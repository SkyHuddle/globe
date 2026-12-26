"""Concept: the list turns the globe. Places lives in a drawer on the map; the country at the top of the list is the one the globe faces."""
from c_map_common import *
CAM = dict(cx=603, cy=1640, radius=1200, lat0=2, lon0=134, roll_deg=0)
TOP = 400


def band(s, k, cont, y, h, sub, size, key, st):
    c = s.c; c.drawPath(rrect(8, y, 386, h, 22), paint(COL[cont]))
    text(s, NAME[k], 24, y + h / 2 + (-2 if h > 60 else 7), size=size, width='semiexpanded', weight='bold', tracking_em=-.02, color=INK)
    if h > 60: text(s, sub, 24, y + h / 2 + 19, size=15, weight='semibold', color=INK)
    else: text(s, sub, 324, y + h / 2 + 5.5, size=15, weight='semibold', color=INK, align='right')
    sticker(s, key, 356, y + h / 2, st, 5)


def main(out=OUT + '02-list-turns-globe.png'):
    s = Screen(); g, px = planet(CAM, [k for k, *_ in COUNTRIES], STATES); s.blit(px, 0, 0)
    P = [(g.project(c['lat'], c['lon']), c['name']) for c in CITIES if c['country'] == 'JPN']; P.sort(key=lambda p: p[0][1])
    for p, n in P: marker(s, p[0] / 3, p[1] / 3, 20); print(n, p[0] / 3, p[1] / 3)
    counts(s, (19, 23, 164)); c = s.c
    c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, 402, 874)); shadow(s, rrect(0, TOP, 402, 520, 34), dy=-4, blur=14, alpha=.45)
    c.drawPath(rrect(0, TOP, 402, 520, 34), paint(0xFF0E0F12)); c.restore()
    c.drawPath(capsule(182, TOP + 7, 38, 5), paint(T.WHITE, .40))
    y = TOP + 22; band(s, 'JPN', 'AS', y, 76, '4 cities', 30, 'japan', 62); y += 76
    for i, (n, yr) in enumerate((('Tokyo', 2024), ('Kyoto', 2024), ('Kanazawa', 2024), ('Hiroshima', 2024))):
        text(s, n, 24, y + 27, size=17, weight='semibold'); text(s, str(yr), 378, y + 27, size=15, color=T.rgba(T.WHITE, .66), align='right'); y += 40
        if i < 3: c.drawRect(skia.Rect.MakeXYWH(24, y, 370, .5), paint(T.WHITE, .16))
    y += 8
    for k, cont, n, key in (('GRC', 'EU', '4 cities', 'greece'), ('BRA', 'SA', '6 cities', 'brazil'), ('NLD', 'EU', '3 cities', 'netherlands')):
        band(s, k, cont, y, 56, n, 22, key, 46); y += 62
    c.drawRect(skia.Rect.MakeLTRB(0, 780, 402, 874), paint(shader=linear(0, 780, 0, 874, [0x000E0F12, 0xE60E0F12, 0xFF0E0F12], [0, .45, 1])))
    s.changed(); nav5.tab_bar2(s, 0); add_button4(s); nav.report()
    status_bar(s); home_indicator(s); print(s.save(out))


if __name__ == '__main__': main()
