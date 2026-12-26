"""First launch 3, the wall mid-way: Brazil has just been ticked. Its sticker jumps out of the tile, the ball has turned to it and its colour lands.
3b, three countries, the last one ticked in the A to Z list a moment ago; its sticker is already gone again.  [b]"""
from q_first_launch_common import *

NINE = ['United States', 'Canada', 'Mexico', 'United Kingdom', 'France', 'Italy', 'Bahamas', 'Spain', 'Brazil']
THREE = ['United States', 'Canada', 'Algeria']


def place(names, t):
    """(x, y, w) of a name's tile on the wall."""
    for j, row in enumerate(rows(names)):
        L = [wide(n, 'body', True) for n, _ in row]; pad = (CONTENT_W - SIDE * (len(row) - 1) - sum(L)) / len(row); x = MARGIN
        for (n, _), w in zip(row, L):
            if n == t: return x, WALL_Y + j * ROW, w + pad
            x += w + pad + SIDE


def main(which='a'):
    s = Screen(); names = NINE if which == 'a' else THREE; iso = dict(ISO, Algeria='DZA')
    cam, last, col = (dict(BALL, lat0=4, lon0=-58), 'BRA', SA) if which == 'a' else (dict(BALL, lat0=33, lon0=-27), 'DZA', AF)
    g, px = globe(cam, [iso[n] for n in names], ('IL',)); show(s, px); land(s, g, last, col)
    if which == 'a': wall(s, WALL_Y, FIRST30, names)
    else:
        n = len(rows(FIRST30)); top = ASK_Y + 18; sky = s.snapshot()[:874 * 3, :, :3].astype(np.float32); y = wall(s, top - (n - 2) * ROW, FIRST30, names)
        put(s, 'All the rest, A to Z', MARGIN, y + 34, 'row'); y += 45
        for t, c in REST[:7]: pick_row(s, y, t, c, t in names); y += LINE
        now = s.snapshot()[..., :3].astype(np.float32); k = np.clip((np.arange(now.shape[0]) / 3 - (top - 5.4)) / 5.4, 0, 1)[:, None, None]; k = k * k * (3 - 2 * k)
        s.blit((sky * (1 - k) + now * k + .5).astype(np.uint8), 0, 0); s.changed()      # the list melts away under the question into the lit air itself, so no dark band lies across the glow
    pin(s, g, 41.88, -87.63, 15); tally(s, len(names), 1, 1, live=0, col=col); back(s); ask(s, 'Where have you been?', '1 of 2', sub='Often visited from the US' if which == 'a' else None)
    foot(s, 'Next: US states', 'caret-right')
    if which == 'a': x, y, w = place(FIRST30, 'Brazil'); pop(s, 'brazil', x + w / 2 - 8, y - 33, 86)      # it covers the row it flies over and no more: "Japan" above stays whole
    done(s, '03-the-wall.png' if which == 'a' else '03b-three-is-enough.png')


if __name__ == '__main__': main(*sys.argv[1:])
