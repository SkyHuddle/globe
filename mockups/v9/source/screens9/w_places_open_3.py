"""Places 08: California unfolded inside the United States. The card's head stays pinned while its list scrolls."""
from w_places_open_common import *

if __name__ == '__main__':
    s = newscreen(); y = Y0; py = y + HEAD; pw = W - 20; C = by_latest(US['CA']); assert len(C) == 7
    s.c.drawPath(rrect(X, y, W, 900, RADIUS.card), paint(0xFF0E2C58)); s.changed()
    head(s, 'united_states', y, '23 of 50 states · 66 cities'); panel(s, PX, py, pw, 900)
    state_row(s, 'IL', PX, py, pw, line=False); state_row(s, 'CA', PX, py + ROW, pw, open_=True)
    # California itself: the same dark-to-map surface as an opened country, one size down
    ty, th, tw = py + 2 * ROW, 8 * ROW, pw; tx = PX; cx, cy = 280, th / 2 - 4
    def shades(img): px = (np.arange(img.shape[1]) + .5) / 3; t = (MT._ramp(px, 90, 206) * .80)[None, :, None]; return img * (1 - t) + NAVY * t
    pr = us_surface(s, tx, ty, tw, th, 37.2, -119.27, 15.9, cx, cy, 1, shades, 'CA')
    for q in sorted(C, key=lambda q: -q['lat']): pin(s, *pr(q['lat'], q['lon']), 17)
    city_rows(s, C, tx, ty, 217, 'Add a city')
    yy = ty + th
    for j, k in enumerate(STATES[2:6]): state_row(s, k, PX, yy + j * ROW, pw, line=j > 0)
    print('list ends', yy, [q['name'] for q in C]); header(s); done(s, '08-state-open.png', fade=(735, 787))
