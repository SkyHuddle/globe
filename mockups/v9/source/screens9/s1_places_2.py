"""Places tab 2: a country opened in place, the list scrolled to it.  python3 s1_places_2.py"""
from s1_places_common import *
ISO, ROW, HEAD, FOOT = 'GBR', 45, 106, 19


def main():
    s = ground(); c = s.c; C = sorted(BY[ISO], key=lambda k: (-max(k['years']), -k['nights'])); H = HEAD + ROW * len(C) + FOOT; L = order(); n = L.index(ISO); col = CONT[ISO]
    y0 = TOP2; y = y0 + BH + GAP; y2 = y + H + GAP; near = [(y0, L[n - 1]), (y2, L[n + 1]), (y2 + BH + GAP, L[n + 2])]; print('card', y, y + H, 'then', y2, y2 + BH + GAP)
    for a in near: spill(s, a[0], CONT[a[1]])
    spill(s, y, CONT[ISO], H, 34)
    for a in near: bar(s, *a)
    slab(s, y, CONT[ISO], H, 34, pool=((284, .255, 58, .85), (292, .66, 74, .42))); fx = 34
    seen(s, NAME[ISO], fx, y + 47, 28, w=230); seen(s, 'First 2016, latest 2026', fx, y + 91, 15.5, SOFT); big(s, NAME[ISO], fx, y + 47, 28, WHITE); first, last = min(k['first_year'] for k in C), max(max(k['years']) for k in C)
    mid(s, ncity(len(C)), fx + .7, y + 71, 16.5, WHITE, weight='semibold'); mid(s, f'First {first}, latest {last}', fx + .7, y + 91, 15.5, SOFT)
    xr = 200
    for j, q in enumerate(C):
        yy = y + HEAD + j * ROW; rule(s, fx, xr, yy); seen(s, q['name'], fx, yy + 29, 18.5); seen(s, str(max(q['years'])), xr, yy + 29, 16.5, SOFT, 'right'); mid(s, q['name'], fx + .7, yy + 29, 18.5, WHITE, weight='semibold'); mid(s, str(max(q['years'])), xr, yy + 29, 16.5, SOFT, align='right')
    # the country itself with a pin for each city, and the way to the Map tab under it
    rings, pts, (rw, rh) = country(ISO, [(k['lat'], k['lon'], 1, k['name']) for k in C])
    gy = y + H - 18 - 44; bx, bw = 220, 150; by = y + 193; bh = gy - 16 - by; k = min(bw / rw, bh / rh); cx, cy = bx + bw / 2, by + bh / 2; print('shape', rw * k, rh * k)
    inlay(s, shape(rings, cx, cy, k), by, by + bh, col)
    for v, u in sorted((float(v), float(u)) for u, v in pts): pin(s, cx + u * k, cy + v * k, col)
    p = rrect(bx - 2, gy, 154, 44, 22); c.save(); c.translate(0, 4); c.drawPath(p, paint(T.BLACK, .34, blur=6)); c.restore(); c.drawPath(p, paint(WHITE)); s.changed(); w = measure('Show on map', size=16, width='normal', weight='semibold'); x = bx + 75 - (w + 26) / 2
    icon(s, 'globe-hemisphere-west', x + 9.5, gy + 22, 20, INK, weight='fill'); mid(s, 'Show on map', x + 26, gy + 27.6, 16, INK, 'semibold')
    for a in near: bar_sticker(s, *a)
    seat(s, ISO, 296, y + 120, 120, 4, 102, dy=6, blur=6); close_button(s, y); nav.report()
    header_small(s, 'Latest first'); finish(s, 'open.png')


if __name__ == '__main__': main()
