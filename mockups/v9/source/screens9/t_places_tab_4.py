"""Places tab 4: searching for 'ba', keyboard up; the tab bar and plus are covered for this moment.  python3 t_places_tab_4.py"""
from t_places_tab_common import *
from b_country_stack_3 import SN
from b_country_stack_4 import keyboard, hit, marked, Q, NB


def main():
    s = ground(); c = s.c; y = 62
    N = [(i, n, 'Country, ' + ncity(len(BY[i])).replace(' ', NB)) for i, n in NAME.items() if hit(n) is not None]
    M = sorted((q for q in cities() if hit(q['name']) is not None), key=lambda q: (hit(q['name']) > 0, -max(q['years']), q['name']))        # names that begin with it, then later words
    A = N + [(q['country'], q['name'], f"{SN[q['state']] if q['state'] else NAME[q['country']]}, {max(q['years'])}") for q in M]; print([a[1:] for a in A])
    y0, h, gp, add, kb = 140, 48, 5, 518, 576; P = [(y0 + j * (h + gp), a) for j, a in enumerate(A)]
    c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 110, 402, add - 4))
    for yy, (i, n, a) in P:
        c.drawPath(rrect(X, yy, W, h, 19), paint(COL[CONT[i]])); marked(s, n, 88, yy + 31, 20.5); mid(s, a, X + W - 18, yy + 30, 15.5, weight='semibold', align='right')
    for yy, (i, *_) in P: sticker(s, i, 52, yy + h / 2, 49, TILT.get(i, -4), maxw=56)
    c.restore(); s.changed()
    # the field, in the place of the title
    c.drawPath(rrect(X, y, 318, 44, 22), paint(T.WHITE, .13)); c.drawPath(rrect(X + .75, y + .75, 316.5, 42.5, 21.25), paint(T.WHITE, .55, stroke=1.5)); s.changed()
    icon(s, 'magnifying-glass', 38, y + 22, 19, WHITE, weight='bold'); w = mid(s, Q, 56, y + 28.4, 18, WHITE, 'semibold')
    c.drawRect(skia.Rect.MakeXYWH(56 + w + 2, y + 11, 2, 22), paint(COL['EU'])); c.drawCircle(312, y + 22, 9.5, paint(T.WHITE, .62)); icon(s, 'x', 312, y + 22, 9.5, 0xFF14161B, weight='bold')
    nav.dark_glass(s, 342, y, 44, 44, shadow=0, tint=.70); icon(s, 'x', 364, y + 22, 18, WHITE, weight='bold')
    mid(s, f'{len(N)} country · {len(M)} cities', TX, 128, 15.5, SECOND)
    # Add stays put above the keyboard; the results scroll under it
    c.drawPath(rrect(X, add, W, 48, 24), paint(0xFF2A2C31)); c.drawCircle(52, add + 24, 16, paint(WHITE)); s.changed(); icon(s, 'plus', 52, add + 24, 17, INK, weight='bold')
    w = mid(s, 'Add “Ba…', 88, add + 30.2, 17.5, WHITE, 'semibold'); mid(s, '” as a new place', 88 + w + .6, add + 30.2, 17.5, WHITE, 'semibold', optical=False)
    keyboard(s, kb); save(s, OUT + '04-search.png')


if __name__ == '__main__': main()
