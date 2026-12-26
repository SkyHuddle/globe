"""Photos 08 again: the same Add a place sheet as q_photos_8.py, over the new globe. Rows, arrows and the sheet's edge are q_map_tab_3's, so 08 and map-tab/03b agree.
flock /tmp/globe.lock python3 screens/q_photos_8b.py"""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
import q_globe as QG
import q_photos_8 as P8
import q_map_tab_3 as M3
from q_map_tab_3 import *
from q_photos_common import BEFORE, finish

if __name__ == '__main__':
    s, y = sheet('Cancel', None, BEFORE, None); y = P8.photos_row(s, y); st = lambda k: lambda cx, cy: MT.sticker(s, k, cx, cy, 50)
    for t, where, k in (('Paris', 'France · No cities yet', 'france'), ('London', 'United Kingdom · No cities yet', 'united_kingdom')):
        hairline(s, NX, R, y); m = y + H / 2; M3.name(s, '', t, where, m, st(k)); plus(s, m); y += H
    hairline(s, NX, R, y); P8.pin_row(s, y); print('rows end', y + H, 'keyboard 576'); keyboard(s); finish(s, '08-add-sheet-row.png')
