"""The Places list screens (01, 04, 05, 06, 07, 12), final pass."""
from w_places_list_common import *
from y_places_common import *
import y_places_common as Y
HEAD, BLOCK = 27, 38                                         # from a block's top: the heading's baseline, the first bar
AIR = 15                                                     # extra air above every heading but the first: 28 above the capitals, 10 below


def header(s, label, sub='19 countries · 164 cities', open_=False):
    put(s, 'Places', MARGIN, 97, 'title'); put(s, sub, MARGIN, 120, 'caption', TEXT_2)
    if label: x = order_button(s, label, open_=open_); search_field(s, MARGIN, ROW1, x - 8 - MARGIN, placeholder='Search places')


def heading(s, y, words, right, color=WHITE):
    put(s, words, MARGIN, y + HEAD, 'row', color)
    if right: put(s, right, RIGHT, y + HEAD, 'caption', TEXT_2, 'right')


def blocks(s, groups, y=LIST, facts=None, first_count=True):
    for n, (words, col, L) in enumerate(groups):
        y += AIR if n else 0
        if y > 780: break
        heading(s, y, words, many(len(L), 'country', 'countries') if n or first_count else None, col); y += BLOCK
        for c in L:
            if y > 790: break
            bar(s, c, y, facts and facts(c)); y += TILE_H + TILE_GAP
        y -= TILE_GAP
    return y


def by_year(L=None): L = L or latest(); return [(str(y), WHITE, [c for c in L if YEAR[c] == y]) for y in sorted({YEAR[c] for c in L}, reverse=True)]


def done(s, name, f=(752, 787)): fade_bottom(s, *f); chrome(s, 1); save(s, OUT + name)
