"""8 Add a year: 'Add years' opens Places at its last group, the places without a date (drawn with the Places flow's own bars). The list is scrolled, so the header is the small one. Costa Rica has just been
tapped: the shared date sheet, as it opens."""
from y_year_wheel_common import *
import y_year_wheel_common as YW
_done = YW.done
from y_places_list_common import heading, bar, dim, BLOCK, AIR, TILE_H
import y_places_common as YP                                 # its header() is the small one of a scrolled list (places-tab/12)
from kit.canvas import linear
from u_kit import *
from x_shared import *
WAITING = ['bahamas', 'canada', 'colombia', 'costa_rica']      # the first of the sixteen, A to Z; the sheet covers the rest


TOP = 188                                                     # the group's heading; Costa Rica's bar ends 10 above the sheet


def main():
    s = Screen(bg=GROUND); ground(s); bar(s, 'italy', TOP - AIR - TILE_H, '1 city \u00b7 2018')      # the last of the three with a year
    s.c.drawRect(skia.Rect.MakeWH(402, 108), paint(GROUND)); s.c.drawRect(skia.Rect.MakeLTRB(0, 108, 402, 126), paint(shader=linear(0, 108, 0, 126, [GROUND, T.rgba(GROUND, 0)]))); s.changed(); YP.header(s)
    heading(s, TOP, 'No date yet', '16 countries')
    b = lambda i: bar(s, WAITING[i], TOP + BLOCK + i * 84, 'Add a year')
    for i in range(4): b(i)
    dim(s, .62); b(3); print('   sheet', date_sheet(s, 'Costa Rica')); _done(s, '08-add-a-year.png')
main()
