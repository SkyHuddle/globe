"""Proof sheet: all 20 map tiles at bar size, and open tiles.  python3 w_places_list_0.py [open]"""
from m_tiles import *
from u_kit import *
import sys, time
C = list(FRAMING)
def sheet():
    s = Screen(16 + 2 * 386, 16 + 10 * 84 + 10, 2, bg=GROUND)
    for n, c in enumerate(C): tile_bar(s, c, 16 + (n % 10) * 84, x=16 + (n // 10) * 386)
    s.save('/mnt/project-files/mockups/v7/places-tab/00-all-tiles.png')
def opened():
    s = Screen(16 + 5 * 386, 16 + 4 * 446, 1, bg=GROUND)
    for n, c in enumerate(C): tile_open(s, c, 16 + (n % 5) * 386, 16 + (n // 5) * 446, 370, 430); sticker(s, c, 64 + (n % 5) * 386, 64 + (n // 5) * 446, 72)
    s.save('/home/user/v2/out/v7/tiles/look-open.png')
if __name__ == '__main__':
    t = time.time(); (opened if 'open' in sys.argv else sheet)(); print(time.time() - t)
