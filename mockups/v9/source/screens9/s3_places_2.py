"""Style 3, luggage tags: the United Kingdom opened as a long ticket.  python3 s3_places_2.py"""
from s3_places_common import *
ISO, ROW, BAND, HEAD, FOOT = 'GBR', 44, 44, 146, 70


def main():
    s = ground(); c = s.c; C = sorted(BY[ISO], key=lambda k: (-max(k['years']), -k['nights'])); H = 572; L = order(); n = L.index(ISO); col = COL[CONT[ISO]]
    y0 = TOP2; y = y0 + BH + GAP; y2 = y + H + GAP; near = [(y0, L[n - 1]), (y2, L[n + 1])]; print('ticket', y, y + H, 'next', y2)
    for a in near: bar(s, *a)
    fx, xr = 34, 204; tear = y + H - FOOT; hole = (fx + 9, y + BAND / 2); b = box(X, y, X + W, y + BAND); b.addRect(skia.Rect.MakeLTRB(X, y + BAND + 3.5, X + W, y + BAND + 6))
    card(s, tag(X, y, W, H, hole, clip=17, clips='lt rt', r=12, tear_y=tear), b, col, hole)
    data(s, CNAME[CONT[ISO]].upper(), 66, y + BAND / 2 + 5, 14, wght=700)
    big(s, NAME[ISO], fx, y + 83, 27, wght=800); first, last = min(k['first_year'] for k in C), max(max(k['years']) for k in C)
    for lab, v, x in (('CITIES', len(C), fx), ('FIRST', first, fx + 62), ('LATEST', last, fx + 124)): field(s, lab, str(v), x, y + 123)
    for j, q in enumerate(C):
        yy = y + HEAD + j * ROW + 23; mid(s, q['name'], fx, yy, 18, weight='semibold'); w = measure(q['name'], size=18, width='normal', weight='semibold'); t = str(max(q['years'])); f = mono(14.5)
        data(s, t, xr, yy, 14.5, align='right')
        for x in np.arange(xr - f.measureText(t) - 8, fx + w + 6, -5): c.drawCircle(float(x), yy - 1.2, .85, paint(INK, .62))
    s.changed()
    rings, pts, (rw, rh) = country(ISO, [(k['lat'], k['lon'], 1, k['name']) for k in C])
    bx, bw, by, bh = 219, 153, y + 212, tear - 14 - (y + 212); k = min(bw / rw, bh / rh); cx, cy = bx + bw / 2, by + bh / 2; print('shape', rw * k, rh * k)
    c.drawPath(shape(rings, cx, cy, k), paint(INK, stroke=1.4)); c.drawPath(shape(rings, cx, cy, k), paint(INK)); s.changed()
    for v, u in sorted((float(v), float(u)) for u, v in pts): pin(s, cx + u * k, cy + v * k, 18.5, fill=col)
    gy = tear + (FOOT - 44) / 2; c.drawPath(rrect(fx, gy, W - 36, 44, 22), paint(INK)); s.changed(); w = measure('Show on map', size=17, width='normal', weight='semibold'); x = X + W / 2 - (w + 28) / 2
    icon(s, 'globe-hemisphere-west', x + 10, gy + 22, 21, CARD, weight='fill'); mid(s, 'Show on map', x + 28, gy + 28, 17, CARD, 'semibold')
    for a in near: bar_sticker(s, *a)
    sticker(s, ISO, 322, y + 137, 126, 4, maxw=104); close_button(s, X + W - 35, y + BAND / 2)
    header_small(s, 'Latest first'); finish(s, 'open.png')


if __name__ == '__main__': main()
