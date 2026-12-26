"""08 California unfolded. The state's row and its cities share one inset box, radius 12; a line drops from its shape to its cities."""
from y_places_open_common import *
if __name__ == '__main__':
    s = newscreen(); y = Y0; C = by_latest(US['CA']); us_ground(s, y); head(s, 'united_states', y, '23 of 50 states · 66 cities'); py = y + HEAD
    state_line(s, 'IL', py, line=False); gy = py + ROW + 2; gx, gw = X + 6, W - 12; n = len(C) + 1; gh = ROW * (n + 1) + 6; k = 13.4
    lift = MT._rgb('#143463')
    def shades(img): px = (np.arange(img.shape[1]) + .5) / 3; t = (MT._ramp(px, 206, 238) * 1.)[None, :, None]; img = img * (1 - t) + lift * t; q = (np.arange(img.shape[0]) + .5) / 3; t = MT._ramp(q, 50, 150)[:, None, None]; return img * (1 - t) + lift * t
    pr = us_surface(s, gx, gy, gw, gh, 37.2, -119.27, k, gw - 3 - 112 / 2, ROW + (gh - ROW) / 2 - 2, RADIUS.tile, shades, 'CA')
    s.c.drawRect(skia.Rect.MakeLTRB(gx + 228, gy + 44, gx + gw, gy + 140), paint(shader=linear(0, gy + 58, 0, gy + 140, [0xFF143463, 0x00143463]))); s.changed()
    s.c.drawPath(rrect(gx + .5, gy + .5, gw - 1, gh - 1, RADIUS.tile - .5), paint(WHITE, .16, stroke=1)); s.changed()
    for q in sorted(C, key=lambda q: -q['lat']): pin(s, *pr(q['lat'], q['lon']), 14); print(q['name'], pr(q['lat'], q['lon']))
    state_line(s, 'CA', gy, open_=True, line=False); cy = gy + ROW
    s.c.drawPath(capsule(MARK - 1, cy + 2, 2, (n - .5) * ROW - 2), paint(WHITE, .22)); s.changed()
    for j in range(n): s.c.drawRect(skia.Rect.MakeXYWH(MARK, cy + (j + .5) * ROW - 1, 14, 2), paint(WHITE, .22))
    city_rows(s, C, NAME_X, cy, X + 242); yy = gy + gh + 2
    for j, k in enumerate(STATES[2:6]): state_line(s, k, yy + j * ROW, line=j > 0)
    header(s); finish(s, '08-state-open.png', (735, 787))
