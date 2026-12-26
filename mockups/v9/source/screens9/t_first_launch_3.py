"""First launch 3 (tabs version), the wall mid-way; 3b, the same wall for three countries, scrolled to where A to Z begins.  python3 t_first_launch_3.py [b]"""
from t_first_launch_common import *

_rows = F0.rows; F0.rows = lambda names, ahead=4: _rows(names, 11 if ahead == 1 else 13, ahead)      # strict A to Z gets a little less air, so short names share a row
CAMERA = dict(cx=603, cy=816, radius=414, lat0=26, lon0=-43, roll_deg=0)
NINE = ['United States', 'Canada', 'Mexico', 'United Kingdom', 'France', 'Italy', 'Bahamas', 'Spain', 'Brazil']


def main(which='a'):
    s = Screen(); P = H + GAP
    if which == 'a':
        g, px = globe(CAMERA, [ISO[n] for n in NINE]); blit(s, px); counts_row(s, (('9', 'countries'), ('1', 'state'), ('1', 'city')), live=0)
        y = PEEK - 6 * P; text(s, 'Where have you been?', 201, y - 19, align='center', **HEAD); wall(s, y, FIRST30, NINE); foot(s, 'Next: US states'); return finish(s, '03-the-wall.png')
    three = ['United States', 'Canada', 'Mexico']; cam = dict(cx=603, cy=3 * (138 + 250), radius=750, lat0=12, lon0=-98, roll_deg=0)
    g, px = globe(cam, [ISO[n] for n in three]); n = len(rows(FIRST30)); gap = 60          # n rows of the common ones; gap holds the heading
    first = PEEK - 3 * P - gap - 4 * P; y = wall(s, first - (n - 4) * P, FIRST30, three); print('rows', n, 'first visible', first)
    text(s, 'All the rest, A to Z', 14, y + 38, size=20, **BIG); wall(s, y + gap, REST, three, ahead=1)
    m = first - GAP                                                      # above this, the globe and the question; the row that has gone up leaves only its lower edge
    s.blit(px[:300 * 3], 0, 0); s.changed(); fade(s, 222, 300, 0, 1); black(s, 299.6, m - 10); fade(s, m - 10.4, m, 1, 0)
    counts_row(s, (('3', 'countries'), ('1', 'state'), ('1', 'city')), live=0)
    text(s, 'Where have you been?', 201, 321, align='center', **HEAD); foot(s, 'Next: US states'); finish(s, '03b-three-is-enough.png')


if __name__ == '__main__': main(*sys.argv[1:])
