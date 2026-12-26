"""09 A choice for the owner: the first-launch wall (first-launch/03, its own functions, tile for tile) with one quiet line about photos.
09a before the tap, 09 what the photos ticked, each with the year of its latest photo.
flock /tmp/globe.lock python3 screens/q_photos_9.py [a|b]"""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
from q_first_launch_common import *
import q_photos_common as P
GOT = {'Canada': 2022, 'Mexico': 2026, 'United Kingdom': 2026, 'Bahamas': 2025, 'Japan': 2024, 'Germany': 2025, 'Brazil': 2026, 'Costa Rica': 2025, 'Iceland': 2026, 'Portugal': 2025, 'Peru': 2026, 'Morocco': 2026}
assert len(GOT) == P.COUNTRIES_N - 1 and all(any(t == n for n, _ in FIRST30) for t in GOT)
CAM = dict(BALL, lat0=27, lon0=-52)                          # one view for both, so that the ball does not jump when the finds land
LINE_Y, DOWN = 453, 42                                       # the photo line's middle; how far the wall stands lower than on first-launch/03


def with_year(s, x, y, w, t, col, year):
    """A name the photos ticked: the same tile, the same tick in the same place; the name rises a little to let its year stand under it."""
    s.c.drawPath(rrect(x, y, w, H, RADIUS.tile), paint(col)); s.changed(); put(s, t, x + w / 2, y + 22, 'body', INK, 'center', strong=True)
    text(s, str(year), x + w / 2, y + 36.6, color=INK_2, align='center', **TYPE['label']); tick(s, x + w - 17, y + 22); s.changed()


def wall_with_years(s, y, names, got):
    """first-launch/03's wall(), row for row; only a tile that has a year is drawn differently."""
    for row in rows(names):
        L = [wide(t, 'body', True) for t, _ in row]; pad = (CONTENT_W - SIDE * (len(row) - 1) - sum(L)) / len(row); x = MARGIN
        for (t, col), w in zip(row, L):
            if t in got: with_year(s, x, y, w + pad, t, col, got[t])
            else: name_tile(s, x, y, w + pad, t, col, t == 'United States', home=t == 'United States')
            x += w + pad + SIDE
        y += ROW


def photo_line(s, found):
    m = LINE_Y; b = m + 5.9
    if found: s.c.drawCircle(MARGIN + 10, m, 10, paint(WHITE)); check(s, MARGIN + 10, m + .3, 4.2, INK, 2.3); put(s, f'{len(GOT)} countries found in your photos', MARGIN + 29, b, 'body'); put(s, 'Undo', RIGHT, b, 'body', WHITE, 'right', strong=True)
    else: icon(s, 'image', MARGIN + 10, m, 20, WHITE, weight='bold'); put(s, 'Find places in my photos', MARGIN + 29, b, 'body'); icon(s, 'caret-right', RIGHT - 6, m, 14, TEXT_2, weight='bold')
    s.changed()


def main(found):
    s = Screen(); names = ['United States'] + (list(GOT) if found else [])
    g, px = globe(CAM, [ISO[n] for n in names], ('IL',)); show(s, px); pin(s, g, 41.88, -87.63, 15); tally(s, len(names), 1, 1, live=0); back(s)
    ask(s, 'Where have you been?', '1 of 2', sub='Often visited from the US'); photo_line(s, found); wall_with_years(s, WALL_Y + DOWN, FIRST30, GOT if found else {})
    foot(s, 'Next: US states', 'caret-right', melt=(784.4, 789)); nav.report(); save(s, P.OUT + ('09-wall-with-photos.png' if found else '09a-wall-before.png'))


if __name__ == '__main__':
    for k in sys.argv[1:] or 'ab': main(k == 'b')
