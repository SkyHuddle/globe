"""Tiles elsewhere 1: Map tab, Mexico tapped. The solid coral card becomes a dark one: the tile's ocean-to-night gradient, and coral light on
its edge falling from the lifted country above. Everything but the card is w_map_tab_2.py.   python3 w_tiles_else_1.py [glass|tile]"""
import sys
from w_map_tab_common import *
from w_map_tab_2 import CAM, lifted
S_ = '/home/user/v2/out/v7/tiles-elsewhere/'
NIGHT, SEA, OCEAN = 0xFF091A36, 0xFF0A2247, 0xFF10407F                    # m_tiles' own water: a step under its dark end, its dark end, its deep sea
X, W, H = MARGIN, CONTENT_W, 160; Y = FLOAT_BOTTOM - H


def shadow(c):
    c.drawPath(rrect(X, Y + 7, W, H, RADIUS.card), paint(T.BLACK, .42, blur=13)); c.drawPath(rrect(X, Y + 1.5, W, H, RADIUS.card), paint(T.BLACK, .34, blur=3))


def night_card(s):
    """No second map: the water of a tile with nobody in it, dark under the words, a little blue left at the far end."""
    c = s.c; shadow(c); p = rrect(X, Y, W, H, RADIUS.card)
    c.drawPath(p, paint(shader=linear(X, Y + H, X + W, Y, [NIGHT, SEA, OCEAN], [0, .55, 1])))
    c.save(); c.clipPath(p, True)
    # coral light from the country above: a soft wash just inside the top edge, then the edge itself
    c.drawPath(p, paint(CORAL, .50, stroke=9, blur=7, shader=linear(0, Y, 0, Y + H, [T.rgba(CORAL, .50), T.rgba(CORAL, .12), T.rgba(CORAL, 0)], [0, .4, .8])))
    c.drawPath(p, paint(CORAL, stroke=3.2, shader=linear(0, Y, 0, Y + H, [CORAL, T.rgba(CORAL, .80), T.rgba(CORAL, .55)], [0, .5, 1])))
    c.restore(); s.changed()


def map_card(s):
    """The literal tile, for comparison, given its best chance: the opened tile's drawing with Mexico small in the only free space."""
    import m_tiles
    shadow(s.c); m_tiles.tile_open(s, 'mexico', X, Y, W, H, pins=False, box=(212, 12, 318, 88)); s.changed()


def words(s):
    put_sticker(s, 'mexico', 61, Y + 47, 62); assert count('MEX') == 10
    put(s, 'Mexico', 102, Y + 44, 'headline'); put(s, '10 cities · Mar 2026', 102, Y + 67, 'caption', T.rgba(WHITE, .86))
    x, yy = X + W - 12 - 18, Y + 12 + 18; s.c.drawCircle(x, yy, 18, paint(WHITE, .16)); s.changed(); icon(s, 'x', x, yy, 17, WHITE, weight='bold')
    b = Y + H - 16 - 50; primary_button(s, 'See all 10 cities', INSET, b, 194); xx = INSET + 204
    s.c.drawPath(capsule(xx, b, 134, 50), paint(WHITE, .16)); s.changed(); put(s, 'Add a city', xx + 67, b + 31.1, 'body', align='center', strong=True)


if __name__ == '__main__':
    kind = (sys.argv + ['glass'])[1]; f = S_ + 'mexico_base.npy'
    if os.path.exists(f): s = Screen(); s.blit(np.load(f), 0, 0); s.changed()
    else:
        names = spaced(CAM, NAMES | {'Cleveland', 'San José'}, gap=17); s = lifted(CAM, 'MEX', names); counts_row(s); wheel_button(s); np.save(f, s.snapshot()[..., :3].copy())
    (night_card if kind == 'glass' else map_card)(s); words(s); chrome(s, 0)
    save(s, OUT + '02-country-tiles.png' if kind == 'glass' else S_ + '02-literal.png')
