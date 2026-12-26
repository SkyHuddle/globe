"""Round 2, screen 2: Places. One section per country: a bold colour band as its header, its places as rows on the dark card below.
python3 /home/user/v2/screens9/r2_02_places.py [out.png]"""
import sys; sys.path.insert(0, '/home/user/v2'); sys.path.insert(0, '/home/user/v2/screens9')
import skia
from collections import defaultdict
from kit import *
from kit import nav, nav3
from passport.util import font, ink_bounds, CONT, CAP
from scenes.world_data import cities
import stickers
from v3_06_places import COL, INK, GROUND, WHITE, M, X, W, R, TOP, GAP, city_line, edge, order_button

CARD, TX, RX = 0xFF1C1E23, 24, 402 - 24
HEAD, ROW2, ROW1 = 70, 51, 43                          # header band; a two-line row; a one-line row
STATE = dict(IL='Illinois', NY='New York', CA='California', UT='Utah')
SOFT = T.rgba(WHITE, .64)


def sections():
    """[(iso, name, count line, sticker, [(title, second line, last year)])]; the counts come from the sample data."""
    by = defaultdict(list)
    for c in cities(): by[c['country']].append(c)
    for L in by.values(): L.sort(key=lambda c: (not c['home'], -c['nights']))
    us = by['USA']; n = len({c['state'] for c in us}); rows = []
    for k, name in STATE.items():
        C = [c for c in us if c['state'] == k]
        rows.append((name, city_line([c['name'] for c in C], 270, dict(size=14)), max(max(c['years']) for c in C)))
    out = [('USA', 'United States', f'{len(us)} cities · {n} states', 'chicago', rows + [(f'{n - len(STATE)} more states', None, None)])]
    for iso, name, key, k in (('MEX', 'Mexico', 'mexico_city', 3), ('PER', 'Peru', 'cusco', 4)):
        C = by[iso]; m = len(C) - k
        out.append((iso, name, f'{len(C)} cities', key, [(c['name'], None, max(c['years'])) for c in C[:k]] + [(f'{m} more cities', None, None)]))
    return out


def section(s, y, iso, name, count, key, rows, tilt):
    hs = [ROW2 if sub else ROW1 for _, sub, _ in rows]; h = HEAD + sum(hs) + 4; c = s.c
    c.save(); c.clipPath(rrect(X, y, W, h, R), True)
    c.drawRect(skia.Rect.MakeXYWH(X, y, W, h), paint(CARD)); c.drawRect(skia.Rect.MakeXYWH(X, y, W, HEAD), paint(COL[CONT[iso]])); c.restore()
    f = font(28, 112.5, 700); b = ink_bounds(name, f)
    c.drawString(name, TX - b.left(), y + 35.5, f, paint(INK)); s.changed()
    text(s, count, TX, y + 55.5, size=15, weight='semibold', color=INK)
    stickers.draw(c, key, RX - 27, y + HEAD / 2, 56, tilt_deg=tilt); s.changed()
    ry = y + HEAD + 1
    for i, ((title, sub, year), rh) in enumerate(zip(rows, hs)):
        if ry > T.H: break
        if i: c.drawRect(skia.Rect.MakeXYWH(TX, ry, X + W - TX, 1 / 3), paint(WHITE, .17)); s.changed()
        more = year is None; cy = ry + rh / 2
        text(s, title, TX, cy + (-2.5 if sub else 6), size=17, weight='medium' if more else 'semibold', color=SOFT if more else WHITE)
        if sub: text(s, sub, TX, cy + 16, size=14, color=SOFT)
        if more: icon(s, 'caret-right', RX - 5, cy, 13, SOFT)
        else: text(s, str(year), RX, cy + 5.4, size=15, color=SOFT, align='right', tnum=True)
        ry += rh
    return y + h + GAP


def main(out='/home/user/v2/out/v9/v3/round2/02-places.png'):
    s = Screen(bg=GROUND); y = TOP
    for sec, tilt in zip(sections(), (-5, 4, -3)): y = section(s, y, *sec, tilt)
    f = font(34, 112.5, 700); b = ink_bounds('Places', f)
    s.c.drawString('Places', M - b.left(), 82 + 34 * CAP / 2, f, paint(WHITE)); s.changed()
    order_button(s, 'By country'); edge(s)
    nav3.tab_bar3(s, 1)
    from kit.nav4 import add_button4
    add_button4(s); status_bar(s); home_indicator(s); print(s.save(out))


if __name__ == '__main__': main(*sys.argv[1:])
