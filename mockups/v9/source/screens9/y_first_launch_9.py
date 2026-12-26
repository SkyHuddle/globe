"""First launch 9, a country with no cities, opened in place in the list of 06: everything above it stays still, what is below moves down by whole bars."""
from y_first_launch_places import *
NAVY = MT._rgb('#0A2247')


if __name__ == '__main__':
    s = Screen(); header(s, 'Add cities as you remember them'); y = bars(s, LIST, [('united_states', '23 states · 1 city', True)])
    y = heading(s, y, 'No cities yet', '18 countries'); h = MT.TILE_H + 4 * STEP; x = MARGIN
    MT.tile_open(s, DAY_ONE[0], x, y, CONTENT_W, h, pins=False, box=(166, 84, 304, 191)); YP._quiet_left(s, x, y, CONTENT_W, h, RADIUS.card, 140, 178, 1.)      # Florida sinks into the navy: nothing runs behind the words
    box = rrect(x, y, CONTENT_W, h, RADIUS.card); s.c.save(); s.c.clipPath(box, True); s.c.drawRect(skia.Rect.MakeLTRB(x, y + 268, x + CONTENT_W, y + h), paint(shader=linear(0, y + 268, 0, y + 304, [T.rgba(0xFF0A2247, 0), T.rgba(0xFF0A2247, .94)]))); s.c.restore(); s.changed()
    YP.head(s, DAY_ONE[0], y, 'No cities yet')              # the closed bar's own words and places; "Remove Bahamas" is in the "..." menu
    put(s, 'Where did', INSET, y + 134, 'row'); put(s, 'you go?', INSET, y + 158, 'row')
    for i, t in enumerate(('Add the cities', 'you remember,', 'big or small')): put(s, t, INSET, y + 184 + i * 21, 'caption', T.rgba(WHITE, .9))
    primary_button(s, 'Add a city in the Bahamas', INSET, y + h - 114, CONTENT_W - 32)
    t = 'Or just add a year'; w = wide(t, 'body') + 28; bx = 201 - w / 2; icon(s, 'calendar-blank', bx + 9, y + h - 34, 19, WHITE, weight='bold'); put(s, t, bx + 28, y + h - 28, 'body')
    bars(s, y + h + MT.TILE_GAP, [DAY_ONE[1]]); print('card', y, y + h); end(s, '09-country-with-no-cities.png', dot=2)
