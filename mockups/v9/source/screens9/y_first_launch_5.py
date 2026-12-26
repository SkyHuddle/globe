"""First launch 5, Ready: one sticker is left for the person, home's; the dot says so. 5b: the next time they open the Map, the same message points at the plus.  [b]"""
from y_first_launch_common import *
from w_first_launch_5 import CAMERA


def main(which='a'):
    s = globe_screen(CAMERA, counts=None, markers=None); g = s.globe
    x, y = pin(s, g, 41.88, -87.63); halo_text(s, 'Chicago', x + 9, y - 3, 15, width='semiexpanded', weight='bold'); tally(s, 19, 23, 1)
    if which == 'a': toast(s, 'Your passport is ready', 'One sticker is yours to stick in', 'chevron', tail_to=2); chrome(s, 0, dot=2, dot_color=COL['NA']); done(s, '05-ready.png')
    else: toast(s, 'Add a place', 'Tap the plus and type its name', 'chevron', tail_to=(346 - 20) / (268 / 3) - .5); chrome(s, 0); done(s, '05b-then-the-plus.png')


if __name__ == '__main__': main(*sys.argv[1:])
