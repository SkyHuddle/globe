"""Places tab 3: the United States opened, by state.  python3 t_places_tab_3.py"""
from t_places_tab_common import *
from b_country_stack_3 import SN, FIPS
ISO, ROW, HEAD = 'USA', 46, 168


def main():
    s = ground(); c = s.c; L = order(); n = L.index(ISO); D = {}; col = COL['NA']; fx, xr = 34, 368
    for q in BY[ISO]: D.setdefault(q['state'], []).append(q)
    assert len(D) == 23 and len(BY[ISO]) == 66
    yr = {k: max(max(q['years']) for q in v) for k, v in D.items()}; S = sorted(D, key=lambda k: (k != 'IL', -yr[k], -len(D[k]), SN[k]))
    y0 = TOP2; y = y0 + BH + GAP; bar(s, y0, L[n - 1]); c.drawPath(rrect(X, y, W, 900, 30), paint(col))
    big(s, NAME[ISO], fx, y + 47, 28); mid(s, '66 cities', fx + .7, y + 71, 16.5, weight='semibold'); mid(s, 'First 2014, latest 2025', fx + .7, y + 91, 15.5)
    big(s, '23 of 50 states', fx, y + 126, 19); p = (234 - fx + 1.7) / 50                   # one tick a state, 23 filled
    for j in range(50): c.drawRect(skia.Rect.MakeXYWH(fx + j * p, y + 136, p - 1.7, 13), paint(INK, 1 if j < 23 else .24))
    # the way to the states map: the Passport tab's own glyph, because it goes to that tab
    yy = y + HEAD; rule(s, fx, xr, yy); icon(s, 'passport', fx + 13, yy + 26, 25, INK, weight='fill'); mid(s, 'See the states map in your passport', 72, yy + 31.4, 16, weight='semibold')
    icon(s, 'caret-right', xr - 6, yy + 26, 14, INK); yy += 52; print('first state', yy)
    for k in S:
        if yy > 874: break
        if yy < 780: rule(s, fx, xr, yy)
        cy = yy + ROW / 2; rings, _, (rw, rh) = state_shape(str(FIPS[k]), []); z = min(28 / rw, 28 / rh)
        c.drawPath(shape(rings, fx + 14, cy, z), paint(INK)); s.changed()
        mid(s, SN[k], 72, cy + 6.4, 18.5, weight='semibold'); mid(s, ncity(len(D[k])), 296, cy + 6, 16.5, align='right')
        mid(s, 'Home' if k == 'IL' else str(yr[k]), xr, cy + 6, 16.5, align='right', weight='semibold' if k == 'IL' else 'medium'); yy += ROW
    bar_sticker(s, y0, L[n - 1]); sticker(s, ISO, 299, y + 108, 108, 4, maxw=104); close_button(s, y, col)
    header_small(s, 'Latest first'); finish(s, '03-united-states.png')


if __name__ == '__main__': main()
