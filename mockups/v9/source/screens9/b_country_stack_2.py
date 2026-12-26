"""Country stack 2: a country opened in place. The list has scrolled: the search row is under the header.  python3 b_country_stack_2.py"""
from b_country_stack_common import *
ISO, ROW, HEAD, FOOT = 'GBR', 44, 90, 12


def main():
    s = ground(); sheet(s, 'full', subtitle='Latest first'); g = s.snapshot().copy(); c = s.c
    C = sorted(BY[ISO], key=lambda k: (-max(k['years']), -k['nights'])); H = HEAD + ROW * len(C) + FOOT; L = order(); n = L.index(ISO)
    y0 = 281; y = y0 + BAR + GAP
    with clip_sheet(s, 'full'):
        bar(s, y0, L[n - 1]); c.drawPath(rrect(X, y, W, H, 28), paint(COL[CONT[ISO]]))
        big(s, NAME[ISO], 32, y + 43, 26.5)
        first, last = min(k['first_year'] for k in C), max(max(k['years']) for k in C)
        mid(s, f'{ncity(len(C))} · first {first}, latest {last}', 32, y + 68, 15, weight='semibold')
        xr = 196
        for j, q in enumerate(C):
            yy = y + HEAD + j * ROW; rule(s, 32, xr, yy)
            mid(s, q['name'], 32, yy + 28.5, 18, weight='semibold'); mid(s, str(max(q['years'])), xr, yy + 28.5, 16, align='right')
        # the country itself with a pin for each city, and the way to the globe under it
        rings, pts, (rw, rh) = country_shape(ISO, [(k['lat'], k['lon'], 1, k['name']) for k in C])
        bx, bw = 219, 148; by, bh = y + 140, H - 140 - 74; k = min(bw / rw, bh / rh); cx, cy = bx + bw / 2, by + bh / 2
        c.drawPath(shape(rings, cx, cy, k), paint(INK)); s.changed()
        for v, u in sorted((float(v), float(u)) for u, v in pts): pin(s, cx + u * k, cy + v * k, 18)
        gy = y + H - 58; c.drawPath(rrect(212, gy, 162, 44, 22), paint(INK)); s.changed()
        mid(s, 'Show on the globe', 293, gy + 27.6, 16, WHITE, 'semibold', align='center')
        yb = y + H + GAP; bar(s, yb, L[n + 1]); bar_sticker(s, y0, L[n - 1]); bar_sticker(s, yb, L[n + 1])
        sticker(s, ISO, 323, y + 54, 138, 4, maxw=106)
    print('card', y, y + H, 'next', yb); fade(s, g, 836, 866); save(s, OUT + '02-country-open.png')


if __name__ == '__main__': main()
