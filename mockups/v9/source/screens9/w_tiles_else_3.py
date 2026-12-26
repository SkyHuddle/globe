"""Tiles elsewhere 3: first launch, the photo offer some days later (w_first_launch_8.py) with map tiles under it."""
from w_tiles_else_bars import *
from w_first_launch_8 import print_

if __name__ == '__main__':
    s = Screen(); header(s, '19 countries · 6 cities'); y = TOP; h = 224
    s.c.drawPath(rrect(MARGIN, y, CONTENT_W, h, RADIUS.card), paint(TILE)); s.changed()
    print_(s, 52, y + 47, -13, 0xFF9B8CFF, 0xFF2B2360); print_(s, 92, y + 46, 11, 0xFFFF9A3D, 0xFF6B2A14); print_(s, 72, y + 43, -2, 0xFF3E8BFF, 0xFF0E5A3C); marker(s, 72, y + 50, 24); s.changed()
    put(s, 'Find the places', 128, y + 35, 'row'); put(s, 'in your photos', 128, y + 59, 'row'); put(s, 'Photos stay on your phone', 128, y + 81, 'caption', TEXT_2)
    quiet_button(s, 'No thanks', INSET, y + 158, CONTENT_W - 32); primary_button(s, 'Look through my photos', INSET, y + 100, CONTENT_W - 32)
    stack2(s, y + h + 12, [('USA', '23 states · 3 cities', True), ('MEX', '2 cities · Mar 2026'), ('ITA', '1 city'), ('CAN', 'Add your first city')])
    fade_bottom(s); chrome(s, 1); done(s, '08-photos-later-tiles.png')
