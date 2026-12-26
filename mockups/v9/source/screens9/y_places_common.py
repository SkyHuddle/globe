"""Shared by every Places screen of the final pass: the closed bar, the head of an opened card (the same bar, so nothing moves when it opens),
the two dark menus, and the one red. On u_kit, m_tiles and x_shared."""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
from w_places_open_common import *
import m_tiles as MT
from x_shared import *
OUT = '/mnt/project-files/mockups/v7/places-tab/'
RED = 0xFFFF5F6B                                             # the one destructive tone, words and marks only, on dark glass and grey
RED_ON_SEA = 0xFFFFA0A7                                      # the same on the maps' blue, where RED would fall to 3 to 1 (this one: 4.56 at the lightest end, 5.1 in the middle)
WATER = 0xFF000000 | int(MT.SEA[1:], 16)                     # the maps' sea at its left end, for a small flat piece; a whole card is sea_card(), in q_places_common
NAVY_CARD = WATER                                            # the old name: an opened card's ground is the sea itself now
# the three shapes that ran under the arrow's disc (or up to the name) a tenth smaller; the rest as in m_tiles
MT.FRAMING['united_states'].update(k=1.84, lat=32.6, cx=292); MT.FRAMING['mexico'].update(k=3.35, cx=282); MT.FRAMING['iceland'].update(k=17.6, cx=283)
# (home sits a little high, so that Alaska's tail stays outside and its longer facts line clears the coast); two smaller and re-centred, so that no island is cut by the bar's edge (Canada up to 83.1 north; the Bahamas end in the open water above Inagua)
MT.FRAMING['canada'].update(k=1.74, lat=62.4, cx=290); MT.FRAMING['bahamas'].update(k=14.6, lat=24.6)


def header(s, label='Latest first'):
    """The compact row of a scrolled list: title, search, order. The order button has the measures of the full header's, so it does not change width on scroll."""
    y = 58; put(s, 'Places', X, y + 31.5, 'headline'); w = 18 + wide(label, 'caption', True) + 8 + 12 + 16; x = RIGHT - w
    glass(s, x, y, w, 44); put(s, label, x + 18, y + 27.4, 'caption', strong=True); icon(s, 'caret-right', x + w - 22, y + 22.4, 13, WHITE, weight='bold', rotate=90); s.changed()
    round_button(s, 'magnifying-glass', x - 8 - 22, y + 22)


def fig(s, t, x, y, col=QUIET, align='right'):
    """A year in a row, in ordinary figures (equal-width ones look like a typewriter here)."""
    w = text(s, str(t), x, y, color=col, align=align, **TYPE['caption']); s.changed(); return w


def _disc(s, cx, cy, ic, turn=0, dy=0, lit=False):
    s.c.drawCircle(cx, cy, 13, paint(WHITE if lit else T.rgba(INK, .72))); s.changed(); icon(s, ic, cx, cy + dy, 14 if ic == 'caret-right' else 18, INK if lit else WHITE, weight='bold', rotate=turn); s.changed()


HOME_FACTS = '23 states · 66 cities'                        # home's closed bar, always with the small house, as in first launch
def bar_words(s, country, y, facts, tail=None, home=False):
    m = y + TILE_H / 2; sticker(s, country, X + 48, m, 66); put(s, tile_name(country), X + 94, m - 4, 'row'); x = X + 94
    if home: icon(s, 'house', x + 6.4, m + 12.4, 15, WHITE, weight='fill'); s.changed(); x += 17
    w = x - X - 94 + put(s, facts, x, m + 18, 'caption')
    if tail: text(s, tail, X + 94 + w, m + 18, color=T.rgba(WHITE, .84), **dict(TYPE['caption'], weight='semibold')); s.changed()


_SEAS = {}
def sea_paint(x, w):
    """The maps' sea as a paint: the very picture MT.sea_rgb draws in a tile, its left edge at x, w wide (so with the same grain, and no step on a tall card)."""
    if w not in _SEAS: _SEAS[w] = skia.Image.fromarray(np.ascontiguousarray(np.dstack([(MT.sea_rgb(384, round(w * 3)) * 255 + .5).astype(np.uint8), np.full((384, round(w * 3)), 255, np.uint8)])), skia.kRGBA_8888_ColorType)
    m = skia.Matrix(); m.setScale(1 / 3, 1 / 3); m.postTranslate(x, 0); return skia.Paint(AntiAlias=True, Shader=_SEAS[w].makeShader(skia.TileMode.kClamp, skia.TileMode.kRepeat, skia.SamplingOptions(skia.FilterMode.kLinear), m))


def _quiet_left(s, x, y, w, h, r, full, clear, a=1.):
    """Plain sea over the end where the words are, so that no crumb of far-off coast shows there. It is the tile's own sea, so nothing of it is seen."""
    c = s.c; c.save(); c.clipPath(rrect(x, y, w, h, r), True); c.saveLayer(skia.Rect.MakeXYWH(x, y, w, h), None); c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), sea_paint(x, w))
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), paint(shader=linear(x + full, 0, x + clear, 0, [T.rgba(WHITE, a), T.rgba(WHITE, a * .5), T.rgba(WHITE, 0)], [0, .5, 1]), blend=skia.BlendMode.kDstIn)); c.restore(); c.restore(); s.changed()


def bar(s, country, y, facts=None, chevron='down', tail=None):
    tile(s, country, X, y, W, TILE_H); _quiet_left(s, X, y, W, TILE_H, RADIUS.card, *{'peru': (238, 272, .97), 'brazil': (206, 226, .98), 'italy': (196, 246, .8)}.get(country, (160, 226, .9))); home = country == 'united_states' and not facts
    bar_words(s, country, y, HOME_FACTS if home else facts or facts_line(country), tail, home)
    if chevron: _disc(s, RIGHT - 24, y + 39, 'caret-right', 90 if chevron == 'down' else 0, .6 if chevron == 'down' else 0)


MORE = (RIGHT - 24 - 44, 39)                                 # the "..." control, 44 left of the arrow: two full touch areas side by side
def head(s, country, y, facts, more=False):
    """An opened card's head is the closed bar, word for word and point for point; only the arrow turns and "..." appears."""
    bar_words(s, country, y, facts); _disc(s, RIGHT - 24, y + 39, 'caret-right', -90, -.6); _disc(s, MORE[0], y + MORE[1], 'dots-three', lit=more)


def city_rows(s, C, x, y, x1, add='Add a city', lines=None):
    """Name, year, arrow. x is where names start, x1 the arrow's right edge. Lines start with the words."""
    for j, q in enumerate(C):
        yy = y + j * ROW
        if j: hairline(s, x, x1, yy)
        put(s, q['name'], x, yy + 28, 'body'); chevron(s, x1 - 4, yy + 22, size=11); fig(s, max(q['years']), x1 - 15, yy + 27.4)
    if add:
        yy = y + len(C) * ROW; hairline(s, x, x1, yy); icon(s, 'plus', x + 7, yy + 22, 15, WHITE, weight='bold'); put(s, add, x + 23, yy + 28, 'body')


def menu(s, x, y, w, items, icons=True):
    """The dark glass menu. items: (words, icon, strong, colour); None is a wider gap before what cannot be taken lightly."""
    rh, gap = 48, 9; h = 12 + sum(gap if i is None else rh for i in items); glass(s, x, y, w, h, RADIUS.card); yy = y + 6; last = None
    for it in items:
        if it is None: s.c.drawRect(skia.Rect.MakeXYWH(x, yy + 1, w, gap - 2), paint(T.BLACK, .30)); s.changed(); yy += gap; last = None; continue
        t, ic, strong, col = it
        if last: hairline(s, x + 52, x + w - 20, yy)
        if ic: icon(s, ic, x + 30, yy + 24, 19 if ic != 'check' else 18, col, weight='bold'); s.changed()
        put(s, t, x + 52, yy + 30, 'body', col, strong=strong); yy += rh; last = it
    return x, y, w, h


def dim(s, a=.58): s.c.drawRect(skia.Rect.MakeWH(402, 874), paint(T.rgba(GROUND, a))); s.changed()
