"""Shared by the Places list screens (w_places_list_1 to 7): header, headings, the list, on the kit and the map tiles."""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
import unicodedata
from screens.r2_04_zoom_country import pin_big
from u_kit import *
from m_tiles import *
import m_tiles as M
OUT = '/mnt/project-files/mockups/v7/places-tab/'
ALL = [c for c in FRAMING if c != 'australia']
CNAME = dict(NA='North America', SA='South America', EU='Europe', AF='Africa', AS='Asia', OC='Oceania')
CONT = {c: M._CONT[M._ISO[c]] for c in ALL}
KEY = {M._ISO[c]: c for c in ALL}
STATE = dict(WI='Wisconsin', CA='California')
YEAR = {c: M._latest(c) for c in ALL}
ROW1 = 140                                                   # the row with search and order
HEAD, BLOCK = 27, 38                                         # from a block's top edge: the heading's baseline, the first bar
LIST = 188                                                   # the list's top edge at rest (just under the row)


def latest(): return sorted(ALL, key=lambda c: (-YEAR[c], -M._MONTH.get(c, 0), tile_name(c)))
def many(n, one, more): return f'{n} {one if n == 1 else more}'


def base():
    s = Screen(bg=GROUND); ground(s); return s


def order_button(s, label, y=ROW1, open_=False):
    w = 18 + wide(label, 'caption', True) + 8 + 12 + 16; x = RIGHT - w; glass(s, x, y, w, 44); nav._seen(s, label, x + 18, y + 16, w - 54, 12, WHITE)
    put(s, label, x + 18, y + 27.4, 'caption', WHITE, strong=True); icon(s, 'caret-right', x + w - 22, y + 22.4, 13, WHITE, weight='bold', rotate=-90 if open_ else 90); s.changed(); return x


def search_field(s, x1, y=ROW1):
    """The same glass as the order button beside it."""
    glass(s, MARGIN, y, x1 - MARGIN, 44); icon(s, 'magnifying-glass', 38, y + 22, 18, TEXT_2, weight='bold'); s.changed(); put(s, 'Search your places', 56, y + 28, 'body', TEXT_2, max_w=x1 - 56 - 16)


def header(s, label, sub='19 countries · 164 cities', open_=False):
    put(s, 'Places', MARGIN, 97, 'title'); put(s, sub, MARGIN, 120, 'caption', TEXT_2)
    if label: x = order_button(s, label, open_=open_); search_field(s, x - 8)


def heading(s, y, words, right, color=WHITE):
    """A block's name on the left margin, its count on the right margin."""
    text(s, words, MARGIN, y + HEAD, color=color, **TYPE['row']); s.changed()            # not put(): a year standing alone needs no equal-width figures (their zero is slashed)
    put(s, right, RIGHT, y + HEAD, 'caption', TEXT_2, 'right')


def blocks(s, groups, y=LIST, facts=None):
    """groups: [(words, colour, countries)]. Heading, bars, heading, bars..."""
    for words, col, L in groups:
        if y > 800: break
        heading(s, y, words, many(len(L), 'country', 'countries'), col); y += BLOCK
        for c in L:
            if y > 800: break
            tile_bar(s, c, y, facts and facts(c)); y += TILE_H + TILE_GAP
        y -= TILE_GAP


def by_year():
    L = latest(); return [('2026', WHITE, [c for c in L if YEAR[c] == 2026]), ('2025', WHITE, [c for c in L if YEAR[c] == 2025]), ('Earlier', WHITE, [c for c in L if YEAR[c] < 2025])]


def pin(s, x, y, h):
    k = h / (7.2 * 3.05 + 1.6); s.c.save(); s.c.translate(x, y); s.c.scale(k, k); pin_big(s, 0, 0, r=7.2); s.c.restore(); s.changed()


def plus_disc(s, cx, cy, d=32):
    s.c.drawCircle(cx, cy, d / 2, paint(WHITE)); s.changed(); icon(s, 'plus', cx, cy, d * .53, INK, weight='bold'); s.changed()


def plain(t): return ''.join(k for k in unicodedata.normalize('NFD', t) if unicodedata.category(k) != 'Mn').lower()


def keyboard(s, y=576):
    """The same keyboard as in Add a place, with the search key."""
    A, B, KB = 0xFF6B6D73, 0xFF46484E, 0xFF2A2B2F; c = s.c; c.drawPath(rrect(0, y, 402, 874 - y + 30, (26, 26, 0, 0)), paint(KB)); y += 11
    def key(x, w, t=None, ic=None, col=A, size=23, ink=WHITE):
        c.drawPath(rrect(x, y + 1.2, w, 43, 8), paint(T.BLACK, .45)); c.drawPath(rrect(x, y, w, 43, 8), paint(col))
        if t: text(s, t, x + w / 2, y + (29.5 if size > 18 else 27.5), size=size, align='center', color=ink)
        if ic: icon(s, ic, x + w / 2, y + 21.5, 22, WHITE, weight='regular')
    for t, x0 in (('qwertyuiop', 4), ('asdfghjkl', 23.8)):
        for i, ch in enumerate(t): key(x0 + i * 39.6, 33.6, ch)
        y += 53
    key(4, 44, ic='arrow-fat-up', col=B)
    for i, ch in enumerate('zxcvbnm'): key(63.4 + i * 39.6, 33.6, ch)
    key(354, 44, ic='backspace', col=B); y += 53
    key(4, 92, '123', col=B, size=17); key(102, 198, 'space', size=17); key(306, 92, 'search', col=0xFFF4F4F6, size=17, ink=INK)
    icon(s, 'smiley', 38, 830, 27, 0xFFD5D7DB, weight='regular'); icon(s, 'microphone', 364, 830, 26, 0xFFD5D7DB, weight='regular'); s.changed()


def fade(s): fade_bottom(s, 735, 779)                        # ends a little sooner than the kit's 787, so no ghost of a half-hidden name is left above the bar


def done(s, name, bar_=True):
    if bar_: fade(s); chrome(s, 1)
    save(s, OUT + name)
