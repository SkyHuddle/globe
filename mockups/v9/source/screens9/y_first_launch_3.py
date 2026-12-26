"""First launch 3, the wall mid-way; 3b, three countries, one of them ticked in the A to Z list, which now looks like the wall.  [b]"""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9']
from passport import util as _U                           # Algeria is not one of the sample countries: tell the globe its number and its continent before it loads
_U.ISO['DZA'], _U.CONT['DZA'] = '012', 'AF'
from y_first_launch_common import *

NINE = ['United States', 'Canada', 'Mexico', 'United Kingdom', 'France', 'Italy', 'Bahamas', 'Spain', 'Brazil']
THREE = ['United States', 'Canada', 'Algeria']


def main(which='a'):
    s = Screen(); names = NINE if which == 'a' else THREE; iso = dict(ISO, Algeria='DZA')
    g, px = globe(dict(BALL, lat0=26, lon0=-43) if which == 'a' else dict(BALL, lat0=30, lon0=-46), [iso[n] for n in names], ('IL',)); show(s, px); edge(s, g, w=.8)
    if which == 'a': wall(s, WALL_Y, FIRST30, names)
    else:
        n = len(rows(FIRST30)); top = ASK_Y + 18; a = s.snapshot()[:int((top - 6) * 3), :, :3].copy(); y = wall(s, top - (n - 2) * ROW, FIRST30, names)
        put(s, 'All the rest, A to Z', MARGIN, y + 34, 'row'); y += 52
        for t, col in REST[:7]: pick_row(s, y, t, col, t in names); y += LINE
        s.blit(a, 0, 0); s.changed(); cover(s, 372.6, top - 5); sink(s, top - 5.4, top, up=True)
    pin(s, g, 41.88, -87.63); tally(s, len(names), 1, 1, live=0); back(s); ask(s, 'Where have you been?', '1 of 2', sub='Often visited from the US' if which == 'a' else None)
    foot(s, 'Next: US states', 'caret-right', melt=(780, 796) if which == 'a' else (772, 789)); done(s, '03-the-wall.png' if which == 'a' else '03b-three-is-enough.png')


if __name__ == '__main__': main(*sys.argv[1:])
