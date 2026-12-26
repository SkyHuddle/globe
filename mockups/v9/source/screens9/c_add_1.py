"""Concept: first launch, a wall of country names you colour in while the globe fills.  python3 c_add_1.py"""
from c_add_common import *

CAMERA = dict(cx=603, cy=810, radius=470, lat0=36, lon0=-40, roll_deg=0)
BEEN = ['USA', 'CAN', 'MEX', 'GBR', 'FRA', 'ITA', 'ESP', 'MAR', 'BRA']
# rows of the wall: name, continent colour, ticked. The commonest first, the rest A to Z by scrolling or search
WALL = [[('United States', NA, 1), ('Canada', NA, 1)],
        [('Mexico', NA, 1), ('France', EU, 1), ('Italy', EU, 1)],
        [('United Kingdom', EU, 1), ('Germany', EU, 0)],
        [('Spain', EU, 1), ('Japan', AS, 0), ('Greece', EU, 0)],
        [('Portugal', EU, 0), ('Morocco', AF, 1)],
        [('Thailand', AS, 0), ('Brazil', SA, 1), ('Ireland', EU, 0)],
        [('Australia', OC, 0), ('Netherlands', EU, 0)],
        [('Egypt', AF, 0), ('Peru', SA, 0), ('Switzerland', EU, 0)],
        [('Costa Rica', NA, 0), ('Iceland', EU, 0)]]
X0, X1, H, GAP, SIZE = 12, 390, 46, 4, 20
SEP = GAP


def main():
    s = Screen(); g, px = globe(CAMERA, BEEN); s.blit(px, 0, 0); s.changed()
    text(s, 'Where have you been?', 201, 96, size=32, tracking_em=-.02, align='center', **BIG)
    # count, on the ground just above the wall
    n = '9'; a = measure(n, size=52, tracking_em=-.03, **BIG); b = measure('countries', size=24, tracking_em=-.01, **BIG); x = 201 - (a + 9 + b) / 2
    text(s, n, x, 484, size=52, tracking_em=-.03, **BIG); text(s, 'countries', x + a + 9, 484, size=24, tracking_em=-.01, **BIG)
    y = 502
    for row in WALL:
        st = dict(size=SIZE, width='semiexpanded', weight='bold', tracking_em=-.012)
        ws = [measure(t, **st) + (22 if on else 0) for t, _, on in row]; pad = (X1 - X0 - GAP * (len(row) - 1) - sum(ws)) / len(row); x = X0
        for (t, col, on), w in zip(row, ws):
            bw = w + pad; s.c.drawPath(rrect(x, y, bw, H, 12), paint(col if on else TILE))
            tx = x + pad / 2
            if on: check(s, tx + 6, y + H / 2, 6, INK, 3); tx += 22
            text(s, t, tx, y + H / 2 + 7.2, color=INK if on else T.WHITE, optical=False, **st)
            if on and False: pass
            x += bw + GAP
        y += H + GAP
    s.changed()
    # bottom: search, and on to the states
    s.c.drawRect(skia.Rect.MakeXYWH(0, 770, 402, 104), skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0, 770), skia.Point(0, 850)], [0x00000000, 0xE6000000]))); s.changed()
    dark_glass(s, 21, 791, 62, 62, tint=.62); icon(s, 'magnifying-glass', 52, 822, 25, T.WHITE)
    dark_glass(s, 95, 791, 286, 62, tint=.62); w = text(s, 'Next, US states', 95 + 130, 829, size=20, align='center', **BIG)
    icon(s, 'caret-right', 95 + 130 + w / 2 + 18, 822, 17, T.WHITE)
    status_bar(s); home_indicator(s); print(s.save(OUT + '01-where-have-you-been.png'))


if __name__ == '__main__': main()
