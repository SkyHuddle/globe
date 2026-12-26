"""The Places list before anything has a date, on the v8 tiles (q_places_common: 88 high, 8 apart, no arrow). Used by first launch 06, 08 and 09."""
import q_air                                                 # more air after a figure that ends in 1
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
import q_places_common as QP                                 # first: it sets where the tiles are kept
from q_first_launch_common import *
from y_first_launch_places import header, heading, DAY_ONE, LIST, BLOCK
STEP, TILE_H = QP.BAR_H + QP.GAP, QP.BAR_H; FIRST = 184 + QP.GAP      # the first tile, 8 under the search field, as on photos/01


def bar(s, k, y, fact=None, home=False):
    QP.map_tile(s, k, y, words=max(wide(MT.tile_name(k), 'row'), wide(fact, 'caption') + (17 if home else 0) if fact else 0, 118 if not fact else 0))
    if fact: QP.bar_words(s, k, y, fact, home)
    else: m = y + TILE_H / 2; MT.sticker(s, k, MARGIN + QP.SX, m, 74); put(s, MT.tile_name(k), MARGIN + QP.TX, m + 7.2, 'row')      # nothing to say yet: the name alone, in the middle


def bars(s, y, L):
    for a in L: bar(s, *((a, y) if isinstance(a, str) else (a[0], y, *a[1:]))); y += STEP
    return y - QP.GAP


def end(s, name, dot=None, fade=(752, 787)): fade_bottom(s, *fade); chrome(s, 1, dot=dot, dot_color=COL['NA']); done(s, name)
