"""First launch 3 (v7), the wall mid-way; 3b, the same wall for three countries, scrolled to where A to Z begins.  python3 w_first_launch_3.py [b]"""
from w_first_launch_common import *

NINE = ['United States', 'Canada', 'Mexico', 'United Kingdom', 'France', 'Italy', 'Bahamas', 'Spain', 'Brazil']


def main(which='a'):
    s = Screen(); names = NINE if which == 'a' else NINE[:3]
    g, px = globe(dict(BALL, **(dict(lat0=26, lon0=-43) if which == 'a' else dict(lat0=30, lon0=-88))), [ISO[n] for n in names], ('IL',)); show(s, px); edge(s, g, w=.8)
    if which == 'a': wall(s, WALL_Y, FIRST30, names)
    else:
        n = len(rows(FIRST30)); top = ASK_Y + 18; a = s.snapshot()[:int((top - 6) * 3), :, :3].copy(); y = wall(s, top - (n - 2) * ROW, FIRST30, names)
        put(s, 'All the rest, A to Z', MARGIN, y + 30, 'row'); y += 42
        for t, col in REST[:7]:                          # one name to a line: easier to scan, and long names fit
            put(s, t, MARGIN, y + 28.2, 'body', strong=True); s.c.drawCircle(RIGHT - 12, y + 22, 11, paint(DIM, stroke=1.6)); hairline(s, MARGIN, RIGHT, y + 46); y += 46
        s.blit(a, 0, 0); s.changed(); cover(s, 372.6, top - 5); sink(s, top - 5.4, top, up=True)       # the row above has gone completely: no empty tile ends under the question
    pin(s, g, 41.88, -87.63); tally(s, len(names), 1, 1, live=0); back(s); ask(s, 'Where have you been?', '1 of 2', sub='Often visited from the US' if which == 'a' else None)
    foot(s, 'Next: US states', 'caret-right'); done(s, '03-the-wall.png' if which == 'a' else '03b-three-is-enough.png')


if __name__ == '__main__': main(*sys.argv[1:])
