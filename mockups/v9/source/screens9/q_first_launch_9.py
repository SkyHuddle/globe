"""First launch 9, a country with no cities, opened in place in the list of 06: what is above stays still, what is below moves down by whole tiles."""
from q_first_launch_places import *

if __name__ == '__main__':
    k = DAY_ONE[0]; assert k == 'bahamas'; X, W_ = MARGIN, CONTENT_W
    s = Screen(); header(s, 'Add cities as you remember them'); y = bars(s, FIRST, [('united_states', '23 states · 1 city', True)])
    y = heading(s, y, 'No cities yet', '18 countries'); h = TILE_H + 3 * STEP
    MT.tile_open(s, k, X, y, W_, h, pins=False, box=(178, 84, 288, 165)); YP._quiet_left(s, X, y, W_, h, RADIUS.card, 140, 178, 1.)      # Florida sinks into the navy: nothing runs behind the words
    n = YP.NAVY_CARD; s.c.save(); s.c.clipPath(rrect(X, y, W_, h, RADIUS.card), True); s.c.drawRect(skia.Rect.MakeLTRB(X, y + 223, X + W_, y + h), paint(shader=linear(0, y + 223, 0, y + 252, [T.rgba(n, 0), T.rgba(n, .94)]))); s.c.restore(); s.changed()
    s.c.save(); s.c.clipPath(rrect(X, y, W_, h, RADIUS.card), True); s.c.drawPath(rrect(X, y, W_, h, RADIUS.card), paint(WHITE, .16, stroke=1.4)); s.c.restore(); s.changed()      # the outline of an opened card, last, all the way round
    QP.head(s, k, y, 'No cities yet')                        # the closed tile's own words and places; "Remove Bahamas" is in the "..." menu
    put(s, 'Where did', INSET, y + 122, 'row'); put(s, 'you go?', INSET, y + 146, 'row')
    for i, t in enumerate(('Add the cities', 'you remember,', 'big or small')): put(s, t, INSET, y + 172 + i * 21, 'caption', T.rgba(WHITE, .9))
    primary_button(s, 'Add a city in the Bahamas', INSET, y + h - 16 - 50 - 8 - 50, W_ - 32); quiet_button(s, 'Add date', INSET, y + h - 16 - 50, W_ - 32)
    bars(s, y + h + QP.GAP, [DAY_ONE[1]]); print('card', y, y + h); end(s, '09-country-with-no-cities.png', dot=2)
