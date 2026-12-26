"""First launch 2 (v7), home lands: one country, one state, one city; the wall has just come to rest under it.  python3 w_first_launch_2.py"""
from y_first_launch_common import *

CAMERA = dict(cx=603, cy=1368, radius=954, lat0=20, lon0=-93, roll_deg=0)
Y = WALL_Y + 3 * ROW                                     # three rows fewer than the wall, on the same grid


def main():
    s = Screen(); g, px = globe(CAMERA, ('USA',), ('IL',)); show(s, px); edge(s, g)
    x, y = pin(s, g, 41.88, -87.63, 34); halo_text(s, 'Chicago', x + 17, y - 15, 17, width='semiexpanded', weight='bold')
    sink(s, 424, 522); cover(s, 521.6, 874); tally(s, 1, 1, 1); back(s)
    ask(s, 'Where have you been?', '1 of 2', Y - (WALL_Y - ASK_Y)); wall(s, Y, FIRST30, {'United States'}); foot(s, 'Next: US states', 'caret-right'); done(s, '02-home-lands.png')


if __name__ == '__main__': main()
