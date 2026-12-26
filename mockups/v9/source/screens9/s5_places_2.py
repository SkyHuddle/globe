"""Places style 5 (big type) 2: the United Kingdom opened in place, no box.  python3 s5_places_2.py"""
from s5_places_common import *
ISO, ROW, HEAD, FOOT = 'GBR', 44, 95, 9


def main():
    s = ground(); c = s.c; C = sorted(BY[ISO], key=lambda k: (-max(k['years']), -k['nights'])); H = HEAD + ROW * len(C) + FOOT; L = order(); n = L.index(ISO); col = COL[CONT[ISO]]
    y0 = TOP2; y = y0 + BH + 14; y2 = y + H + 6; near = [(y0, L[n - 1]), (y2, L[n + 1]), (y2 + BH + GAP, L[n + 2])]; print('open', y, y + H, 'then', y2, y2 + BH + GAP)
    for j, a in enumerate(near): bar(s, *a, line=j > 0)
    c.drawPath(rrect(X, y, 3, H, 1.5), paint(col)); s.changed(); fx, xe = 34, X + W                                   # the thin rule: how far the open country runs
    set_name(s, NAME[ISO], fx, y + 42, xe - fx, size=46, color=col, trk=-.026); first, last = min(k['first_year'] for k in C), max(max(k['years']) for k in C)
    quiet(s, fx + .5, y + 71, f'{ncity(len(C))} · First {first}, latest {last}', col)
    xr = 204
    for j, q in enumerate(C):
        yy = y + HEAD + j * ROW; hair(s, fx, xr, yy, .20); mid(s, q['name'], fx + .7, yy + 28.5, 19, WHITE, weight='semibold'); mid(s, str(max(q['years'])), xr, yy + 28.5, 16.5, SECOND, align='right')
    # the country itself with a pin for each city, and the way to the Map tab under it
    rings, pts, (rw, rh) = country(ISO, [(k['lat'], k['lon'], 1, k['name']) for k in C])
    gy = y + H - FOOT - 46; bx, bw = 226, 156; by = y + 203; bh = gy - 12 - by; k = min(bw / rw, bh / rh); cx, cy = bx + bw / 2, by + bh / 2; print('shape', rw * k, rh * k)
    p = shape(rings, cx, cy, k); c.drawPath(p, paint(col)); s.changed()
    for v, u in sorted((float(v), float(u)) for u, v in pts): pin(s, cx + u * k, cy + v * k, 18)
    c.drawPath(rrect(xe - 160, gy, 160, 44, 22), paint(WHITE)); s.changed(); w = measure('Show on map', size=16, width='normal', weight='semibold'); x = xe - 80 - (w + 26) / 2
    icon(s, 'globe-hemisphere-west', x + 9.5, gy + 22, 20, INK, weight='fill'); mid(s, 'Show on map', x + 26, gy + 27.6, 16, INK, 'semibold')
    for a in near: bar_sticker(s, *a)
    sticker(s, ISO, 298, y + 142, 104, 4, maxw=100); close_button(s, xe - 18, y + 67)
    header_small(s, 'Latest first'); finish(s, '5-big-type-open.png')


if __name__ == '__main__': main()
