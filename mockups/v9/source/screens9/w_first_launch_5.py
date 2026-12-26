"""First launch 5 (v7), Ready: the Map tab with home in the middle, and the one toast whose tail shows where the passport is.  python3 w_first_launch_5.py"""
from w_first_launch_common import *

CAMERA = dict(cx=640, cy=1542, radius=1124, lat0=26, lon0=-84, roll_deg=20)     # the Map's own globe, same size and place, turned so home is near the middle


def main():
    s = globe_screen(CAMERA, counts=None, markers=None); g = s.globe
    x, y = pin(s, g, 41.88, -87.63); print('home', x, y); halo_text(s, 'Chicago', x + 9, y - 3, 15, width='semiexpanded', weight='bold')
    tally(s, 19, 23, 1); toast(s, 'Your passport is ready', 'We stuck 19 stickers in for you', 'chevron', tail_to=2); chrome(s, 0); done(s, '05-ready.png')


if __name__ == '__main__': main()
