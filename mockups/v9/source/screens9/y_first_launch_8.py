"""First launch 8, some days later: the photo offer, smaller, with both answers on one row. Home's sticker is stuck in: no dot."""
from y_first_launch_places import *
from w_first_launch_8 import print_

if __name__ == '__main__':
    s = Screen(); header(s, '19 countries · 6 cities'); y, h = LIST, 160
    s.c.drawPath(rrect(MARGIN, y, CONTENT_W, h, RADIUS.card), paint(TILE)); s.changed(); X = 36
    print_(s, X + 20, y + 50, -13, 0xFF9B8CFF, 0xFF2B2360); print_(s, X + 60, y + 49, 11, 0xFFFF9A3D, 0xFF6B2A14); print_(s, X + 40, y + 46, -2, 0xFF3E8BFF, 0xFF0E5A3C); marker(s, X + 40, y + 53, 24); s.changed(); tx = 132
    put(s, 'Find the places', tx, y + 34, 'row'); put(s, 'in your photos', tx, y + 57, 'row'); put(s, 'Photos stay on your phone', tx, y + 79, 'caption', TEXT_2)
    w = 106; quiet_button(s, 'Not now', INSET, y + 96, w); primary_button(s, 'Look in my photos', INSET + w + 8, y + 96, CONTENT_W - 32 - w - 8)
    y = bars(s, y + h + 12, [('united_states', '23 states · 3 cities', True), ('italy', '1 city'), ('mexico', '2 cities')])
    y = bars(s, heading(s, y, 'No cities yet', '16 countries'), [k for k in DAY_ONE if k not in ('italy', 'mexico')][:2]); end(s, '08-photos-later.png')
