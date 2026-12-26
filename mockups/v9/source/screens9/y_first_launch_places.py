"""The Places list before anything has a date: home, then countries with cities, then a group called "No cities yet". No order button: there is nothing to order.
Bars are m_tiles bars, 78 high, 6 apart. Used by first launch 06, 08 and 09."""
from y_first_launch_common import *
import m_tiles as MT
import y_places_common as YP                                 # the Places tab's own bar, opened head and framing, so nothing differs between the two
LIST, STEP, BLOCK, NX = 196, MT.TILE_H + MT.TILE_GAP, 53, MARGIN + 94               # a block: 28 above its heading, 10 below


def header(s, sub):
    ground(s); put(s, 'Places', MARGIN, 97, 'title'); put(s, sub, MARGIN, 120, 'caption', TEXT_2); search_field(s, MARGIN, 140, CONTENT_W, placeholder='Search places')


def bar(s, k, y, fact=None, home=False):
    m = y + MT.TILE_H / 2
    if fact and not home: YP.bar(s, k, y, fact); return
    MT.tile(s, k, MARGIN, y, CONTENT_W, MT.TILE_H); YP._quiet_left(s, MARGIN, y, CONTENT_W, MT.TILE_H, RADIUS.card, 160, 226, .9); MT.sticker(s, k, MARGIN + 48, m, 66)
    put(s, MT.tile_name(k), NX, m - 4 if fact else m + 7.2, 'row'); YP._disc(s, RIGHT - 24, m, 'caret-right', 90, .6)
    if home: icon(s, 'house', NX + 6.4, m + 12.4, 15, WHITE, weight='fill'); w = put(s, fact, NX + 17, m + 18, 'caption'); print('home line ends', NX + 17 + w)


def bars(s, y, L):
    for a in L: bar(s, *((a, y) if isinstance(a, str) else (a[0], y, *a[1:]))); y += STEP
    return y - MT.TILE_GAP


def heading(s, y, words, right):
    """At the end of the block above. Returns where its first bar goes."""
    put(s, words, MARGIN, y + 42.5, 'row'); put(s, right, RIGHT, y + 42.5, 'caption', TEXT_2, 'right'); return y + BLOCK


def az(*keys):
    """Countries inside this list always run A to Z by the name on the bar; home stands first, above them."""
    return sorted(keys, key=MT.tile_name)


DAY_ONE = az(*(k for k in MT._ISO if k not in ('united_states', 'australia')))      # the eighteen ticked besides home
assert len(DAY_ONE) == 18


def end(s, name, dot=None):
    fade_bottom(s, 752, 787); chrome(s, 1, dot=dot, dot_color=COL['NA']); done(s, name)
