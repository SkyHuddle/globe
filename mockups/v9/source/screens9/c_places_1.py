"""Places idea: Country stack. Every country is one bar in its colour with its sticker; tap one and it springs open in place.
python3 /home/user/v2/screens9/c_places_1.py [out.png]"""
from c_places_common import *

X, W, R, TOP, BAR, GAP = 8, 386, 26, 116, 62, 6
ORDER = ['PER', 'MAR', 'GBR', 'BRA', 'MEX']            # by latest visit: November, October, July, May, March 2026
OPEN, HOPEN = 'GBR', 446
TILT = dict(PER=-5, MAR=4, GBR=-4, BRA=5, MEX=-3)
HOLE = 0xFFE37F22                                     # the country on its own colour: one step deeper


MONTH = {t['country']: t['month'][:3] for t in trips_2026()}


def sub(iso): n = len(BY[iso]); return f'{n} cities'


def bar(s, y, iso, h=BAR):
    c = s.c; c.drawPath(rrect(X, y, W, h, R), paint(COL[CONT[iso]]))
    big(s, NAME[iso], 92, y + 31, 23, INK); text(s, sub(iso), 92, y + 49.5, size=15, weight='medium', color=INK)
    text(s, f"{MONTH[NAME[iso]]} {max(max(k['years']) for k in BY[iso])}", 346, y + h / 2 + 5.5, size=16, weight='semibold', color=INK, align='right', tnum=True)
    icon(s, 'caret-right', 366, y + h / 2, 14, INK, rotate=90)


def opened(s, y, iso):
    c = s.c; col = COL[CONT[iso]]; C = sorted(BY[iso], key=lambda k: (-max(k['years']), -k['nights']))
    c.drawPath(rrect(X, y, W, HOPEN, R), paint(col))
    for i, word in enumerate(NAME[iso].split()): big(s, word, 24, y + 46 + 37 * i, 37, INK)
    text(s, sub(iso), 24, y + 108, size=17, weight='semibold', color=INK)
    first, last = min(min(k['years']) for k in C), max(max(k['years']) for k in C)
    text(s, f'First in {first}, latest in {last}', 24, y + 129, size=15, weight='medium', color=INK)
    # the country itself, with a pin for each city
    rings, pts, (rw, rh) = country_shape(iso, [(k['lat'], k['lon'], 1, k['name']) for k in C])
    bw, bh = 176, 262; k_ = min(bw / rw, bh / rh); cx, cy = 296, y + 296
    p = skia.Path()
    for r in rings: p.addPoly([skia.Point(cx + float(a) * k_, cy + float(b) * k_) for a, b in r], True)
    c.drawPath(p, paint(INK, stroke=2.6)); c.drawPath(p, paint(INK)); s.changed()
    P = sorted((cy + v * k_, cx + u * k_) for u, v in pts)
    for py, px_ in P: marker(s, px_, py, 19)
    s.changed()
    # its cities
    ry, rh_ = y + 143, 32.5
    for i, q in enumerate(C):
        yy = ry + i * rh_
        c.drawRect(skia.Rect.MakeXYWH(24, yy, 160, .8), paint(INK, .28))
        text(s, q['name'], 24, yy + 22, size=17, weight='semibold', color=INK)
        text(s, str(max(q['years'])), 184, yy + 21.8, size=15, weight='medium', color=INK, align='right', tnum=True)
    # the way on
    yy = y + HOPEN - 40
    c.drawRect(skia.Rect.MakeXYWH(24, yy + .0, 160, .8), paint(INK, .28))
    text(s, 'Show on map', 24, yy + 24, size=16, weight='semibold', color=INK)
    icon(s, 'caret-right', 178, yy + 18.5, 13, INK)


def main(out=OUT + '01-country-stack.png'):
    s = Screen(bg=GROUND); y = TOP; S = []
    for iso in ORDER:
        if iso == OPEN: opened(s, y, iso); S.append((iso, 318, y + 58, 146, 4)); y += HOPEN + GAP
        else: bar(s, y, iso); S.append((iso, 50, y + BAR / 2, 68, TILT[iso])); y += BAR + GAP
    for a in S: sticker(s, *a[:4], tilt=a[4])
    from v3_06_places import order_button
    big(s, 'Places', M, 82 + 34 * CAP / 2, 34); order_button(s, 'Latest first')
    chrome(s); print(s.save(out))


if __name__ == '__main__': main(*sys.argv[1:])
