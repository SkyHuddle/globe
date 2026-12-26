"""The Places list as screens 6 and 8 need it: the flat bars as they are now (their colour style is being chosen elsewhere), on the kit."""
from t_places_tab_common import bar_sticker, NAME, CONT, when
from w_first_launch_common import *

BH, STEP, TOP, TX = 76, 82, 201, 114


def header(s, sub, order='Latest first'):
    """The Places tab's own header, so nothing moves between day one and day thirty."""
    ground(s); put(s, 'Places', MARGIN, 97, 'title'); put(s, sub, MARGIN, 120, 'caption', TEXT_2); y = 140; ow = wide(order, 'caption', True) + 52
    s.c.drawPath(capsule(MARGIN, y, CONTENT_W - ow - 8, 44), paint(TILE)); s.changed(); icon(s, 'magnifying-glass', 38, y + 22, 18, TEXT_2, weight='bold'); put(s, 'Search your places', 56, y + 28.1, 'body', TEXT_2)
    glass(s, RIGHT - ow, y, ow, 44); put(s, order, RIGHT - ow + 18, y + 27.4, 'caption', WHITE, strong=True); icon(s, 'caret-right', RIGHT - 22, y + 22.6, 13, WHITE, weight='bold', rotate=90); s.changed()


def bar(s, y, i, fact=None, date=None, home=False):
    s.c.drawPath(rrect(MARGIN, y, CONTENT_W, BH, RADIUS.card), paint(COL[CONT[i]])); s.changed(); cy = y + BH / 2
    put(s, NAME[i], TX, cy - 3 if fact else cy + 7.2, 'row', INK); x = TX
    if home: w = put(s, 'Home', RIGHT - 44, cy + 19, 'caption', INK_2, 'right'); icon(s, 'house', RIGHT - 44 - w - 11, cy + 13.4, 14, INK, weight='fill')
    if fact: put(s, fact, x, cy + 19, 'caption', INK_2)
    if date: put(s, date, RIGHT - 44, cy + 19, 'caption', INK_2, 'right')
    icon(s, 'caret-right', RIGHT - 24, cy, 15, INK, weight='bold', rotate=90); s.changed()


def stack(s, y, L):
    ys = [y + n * STEP for n in range(len(L))]
    for y, a in zip(ys, L): bar(s, y, *a) if isinstance(a, tuple) else bar(s, y, a)
    for y, a in zip(ys, L): bar_sticker(s, y, a[0] if isinstance(a, tuple) else a)
