"""The Places list as first launch needs it, bars as map tiles. Header, words and chrome are w_first_launch_places.py's own; only the bars change.
A brand-new person has countries with no city yet, and most rows then say only the name: tile_bar always writes a facts line, so those rows are laid out here."""
from w_first_launch_places import *
import m_tiles as MT
KEY = dict(USA='united_states', CAN='canada', MEX='mexico', GBR='united_kingdom', FRA='france', ITA='italy', BHS='bahamas')
OUT2 = OUT; STEP2 = MT.TILE_H + MT.TILE_GAP; NX = MARGIN + 94


def bar2(s, y, i, fact=None, home=False):
    k = KEY[i]; m = y + MT.TILE_H / 2
    if home:                                                  # the house leads the facts line: beside the name it would stand on California
        MT.tile_bar(s, k, y, ' '); icon(s, 'house', NX + 5.8, m + 12.6, 14, WHITE, weight='fill'); w = put(s, fact, NX + 16, m + 18, 'caption'); print('home facts end', NX + 16 + w - MARGIN, 'of 256')
    elif fact: MT.tile_bar(s, k, y, fact)
    else:                                                     # one line only: the name sits on the bar's middle, everything else is where tile_bar puts it
        MT.tile(s, k, MARGIN, y, CONTENT_W, MT.TILE_H); MT.sticker(s, k, MARGIN + 48, m, 66); put(s, MT.tile_name(k), NX, m + 7.2, 'row')
        cx = RIGHT - 24; s.c.drawCircle(cx, m, 13, paint(INK, .72)); s.changed(); icon(s, 'caret-right', cx, m + .6, 14, WHITE, weight='bold', rotate=90); s.changed()


def stack2(s, y, L):
    for n, a in enumerate(L): bar2(s, y + n * STEP2, *(a if isinstance(a, tuple) else (a,)))
