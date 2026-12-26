"""First launch 3, the wall mid-way; 3b, the same wall for someone with three countries, scrolled to where A to Z begins.  python3 b_first_launch_3.py [b]"""
from b_first_launch_common import *

CAMERA = dict(cx=603, cy=816, radius=414, lat0=26, lon0=-43, roll_deg=0)
NINE = ['United States', 'Canada', 'Mexico', 'United Kingdom', 'France', 'Italy', 'Bahamas', 'Spain', 'Brazil']


def main(which='a'):
    s = Screen()
    if which == 'a':
        g, px = globe(CAMERA, [ISO[n] for n in NINE]); blit(s, px); counts_row(s, (('9', 'countries'), ('1', 'state'), ('1', 'city')), live=0)
        text(s, 'Where have you been?', 201, 452, align='center', **HEAD); wall(s, 471, FIRST30, NINE); bottom(s, 'search', 'Next: US states'); return finish(s, '03-the-wall.png')
    three = ['United States', 'Canada', 'Mexico']; cam = dict(cx=603, cy=3 * (138 + 250), radius=750, lat0=12, lon0=-98, roll_deg=0)
    g, px = globe(cam, [ISO[n] for n in three]); blit(s, px); fade(s, 236, 300, 0, 1); s.c.drawRect(skia.Rect.MakeLTRB(0, 299.6, 402, 874), paint(T.BLACK)); s.changed()
    y = wall(s, 344 - 7.5 * (H + GAP), FIRST30, three)
    print('rest starts', y); text(s, 'All the rest, A to Z', 14, y + 30, size=20, **BIG); wall(s, y + 46, REST, three, ahead=1)
    a = s.snapshot(); a[:334 * 3] = 0; s.changed(); blit_top(s, px); counts_row(s, (('3', 'countries'), ('1', 'state'), ('1', 'city')), live=0)
    text(s, 'Where have you been?', 201, 318, align='center', **HEAD); fade(s, 334, 350, 1, 0); bottom(s, 'search', 'Next: US states'); finish(s, '03b-three-is-enough.png')


def blit_top(s, px): s.blit(px[:300 * 3], 0, 0); fade(s, 222, 300, 0, 1)


if __name__ == '__main__': main(*sys.argv[1:])
