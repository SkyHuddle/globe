"""First launch 6 (tabs version), the first minute after: the Places tab with nineteen countries and one city.
Ground, title, bar size and the soft edge under the tab bar are the Places tab's own (t_places_tab_common).  python3 t_first_launch_6.py"""
from t_first_launch_common import *
from t_first_launch_common import finish as done
import t_common as K
from kit import nav
import t_places_tab_common as P

TOP, STEP = 135, 76 + 6
ORDER = ['United States', 'Canada', 'Mexico', 'United Kingdom', 'France', 'Italy', 'Bahamas', 'Spain', 'Germany']    # home, then the order they were ticked on the wall


def bar(s, y, i):
    """The Country stack's bar. Nothing has a city or a date yet, so its second line is the next thing to do and its mark is a plus."""
    s.c.drawPath(rrect(P.X, y, P.W, 76, P.R), paint(P.COL[P.CONT[i]])); cy = y + 38; x = 114; xr = P.X + P.W - 25
    f = P.fit_font(P.NAME[i], xr - 23 - x, 26, 20, hi=112.5); b = P.ink_bounds(P.NAME[i], f); s.c.drawString(P.NAME[i], x - b.left(), cy - 1, f, paint(INK))
    if i == 'USA': icon(s, 'house', x + 8, cy + 15.9, 16, INK, weight='fill'); P.mid(s, 'Chicago', x + 20, cy + 22, 16.5, weight='semibold'); icon(s, 'caret-right', xr, cy + .5, 15, INK, rotate=90)
    else:
        P.mid(s, 'Add your first city', x, cy + 22, 16.5, weight='semibold'); q = paint(INK, stroke=2.8)
        s.c.drawLine(xr - 7.5, cy, xr + 7.5, cy, q); s.c.drawLine(xr, cy - 7.5, xr, cy + 7.5, q)
    s.changed()


def main():
    s = P.ground(); P.big(s, 'Places', P.TX, 95, 34, T.WHITE); P.mid(s, 'Add cities as you remember them.', P.TX, 118, 17, 0xFFD5D8DE)
    L = [ISO[n] for n in ORDER]; ys = [TOP + n * STEP for n in range(len(L))]
    for y, i in zip(ys, L): bar(s, y, i)
    for y, i in zip(ys, L): P.bar_sticker(s, y, i)
    P.under_bar(s); K.chrome(s, 1, dot=2); nav.report(); done(s, '06-places-first-minute.png')


if __name__ == '__main__': main()
