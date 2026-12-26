"""08 The Add a place sheet as it opens, with one lasting row under the field: Find places in my photos."""
import y_map_tab_3 as A
from y_map_tab_3 import *
from q_photos_common import OUT as O8, BEFORE, finish, photo


def pin_row(s, y):
    """y_map_tab_3's row; its name is set as every action in this sheet is: 17 bold. A place is 20 medium."""
    m = y + H / 2; s.c.drawPath(rrect(X + 2, m - 22, 44, 44, RADIUS.tile), paint(WHITE, .14)); s.changed(); icon(s, 'map-pin', X + 24, m, 25, WHITE, weight='fill')
    put(s, 'Drop a pin on the map', NX, m - 1.5, 'body', strong=True); put(s, 'Move the globe under the pin', NX, m + 19, 'caption', TEXT_2); A.chevron(s, m)


A.pin_row = pin_row                                          # so that map-tab/03 and 03b, which take their rows from here and from y_map_tab_3, say it the same way


def photos_row(s, y, h=71):
    """An action, like the pin row: 17 bold, one line. As high as every other row."""
    m = y + h / 2
    for dx, dy, n, a in ((5, -4, 'dusk', -0), (-5, 3, 'terraces', 0)): s.c.drawPath(rrect(X + 24 + dx - 15, m + dy - 15, 30, 30, 8), paint(0xFF1F2024, stroke=3)); photo(s, n, X + 24 + dx - 15, m + dy - 15, 30, r=8)
    put(s, 'Find places in my photos', NX, m + 6, 'body', strong=True); chevron(s, m); return y + h


if __name__ == '__main__':
    s, y = sheet('Cancel', None, BEFORE, None); y = photos_row(s, y); st = lambda k: lambda cx, cy: MT.sticker(s, k, cx, cy, 50)
    for t, where, k in (('Paris', 'France · No cities yet', 'france'), ('London', 'United Kingdom · No cities yet', 'united_kingdom')):
        hairline(s, NX, R, y); m = y + H / 2; name(s, '', t, where, m, st(k)); plus(s, m); y += H
    hairline(s, NX, R, y); pin_row(s, y); print('rows end', y + H); keyboard(s); finish(s, '08-add-sheet-row.png')
