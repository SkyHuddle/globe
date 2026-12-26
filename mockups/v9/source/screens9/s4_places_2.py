"""Style 4, map tiles: a country opened in place as a taller map.  python3 s4_places_2.py"""
from s4_places_common import *
ISO, ROW, HEAD = 'GBR', 45.5, 98


def main():
    s = ground(); C = sorted(BY[ISO], key=lambda k: (-max(k['years']), -k['nights'])); H = 485; L = order(); n = L.index(ISO)
    y0 = TOP2; y = y0 + BH + GAP; y2 = y + H + GAP; near = [(y0, L[n - 1]), (y2, L[n + 1]), (y2 + BH + GAP, L[n + 2])]; print('card', y, y + H, 'then', y2, y2 + BH + GAP)
    for a in near: bar(s, *a)
    # the map: Brighton clears the button, the whole coast from Kent to the Hebrides clears the list
    img, proj = map_tile(ISO, W, H, 54.6, -2.4, 34.5, 277, 256, line=2.0, seat=1.6, soft=.8)
    v = np.clip((112 - np.arange(H * 3) / 3) / 60, 0, 1); v = (v * v * (3 - 2 * v) * .62)[:, None, None]; img = img * (1 - v) + np.array([7, 20, 39], np.float32) / 255 * v
    lay(s, img, X, y, 28)
    f = fit_font(NAME[ISO], 214, 27, 20, hi=112.5); b = ink_bounds(NAME[ISO], f); s.c.drawString(NAME[ISO], 114 - b.left(), y + 38, f, paint(WHITE)); s.changed()
    first, last = min(k['first_year'] for k in C), max(max(k['years']) for k in C)
    mid(s, ncity(len(C)), 114, y + 59.5, 16, WHITE, weight='semibold'); mid(s, f'First {first}, latest {last}', 114, y + 79.5, 15.5, WHITE)
    # pins first, so the glass can pass over the sea west of them
    for a, b_, q in sorted((-k['lat'], k['lon'], k['name']) for k in C): u, w_ = proj(-a, b_); pin(s, X + u, y + w_, 21)
    px, pw, ph = X + 10, 174, 8 * ROW + 6; py = y + H - 10 - ph; nav.dark_glass(s, px, py, pw, ph, rt=19, rb=19, tint=.74, shadow=.20, blur=10)
    for j, q in enumerate(C):
        yy = py + 3 + j * ROW
        if j: s.c.drawRect(skia.Rect.MakeLTRB(px + 14, yy, px + pw - 14, yy + 2 / 3), paint(WHITE, .20)); s.changed()
        mid(s, q['name'], px + 14, yy + 29.3, 18, WHITE, weight='semibold'); mid(s, str(max(q['years'])), px + pw - 14, yy + 29.3, 16, 0xFFD5DEE8, align='right')
    bw = 154; bx, gy = X + W - 14 - bw, y + H - 14 - 44; s.c.drawPath(rrect(bx, gy + 2, bw, 44, 22), paint(T.BLACK, .40, blur=6)); s.c.drawPath(rrect(bx, gy, bw, 44, 22), paint(WHITE)); s.changed()
    w = measure('Show on map', size=16, width='normal', weight='semibold'); x = bx + bw / 2 - (w + 26) / 2
    icon(s, 'globe-hemisphere-west', x + 9.5, gy + 22, 20, INK, weight='fill'); mid(s, 'Show on map', x + 26, gy + 27.6, 16, INK, 'semibold')
    for a in near: bar_sticker(s, *a)
    sticker(s, ISO, 64, y + 48, 84, TILT[ISO], maxw=84)
    s.c.drawCircle(X + W - 28, y + 30, 17, paint(WHITE)); s.changed(); icon(s, 'caret-right', X + W - 28, y + 29.3, 15, INK, weight='bold', rotate=-90)
    header_small(s, 'Latest first'); finish(s, '4-map-tiles-open.png')


if __name__ == '__main__': main()
