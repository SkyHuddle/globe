"""Country stack 5: the same bars by continent, one block per continent under its label.  python3 b_country_stack_5.py"""
from b_country_stack_common import *


def main():
    s = ground(); sheet(s, 'full'); field_row(s, 278, 'By continent'); g = s.snapshot().copy(); L = order(); y = 334; P = []; IN = 2; HD = 44
    with clip_sheet(s, 'full'):
        for q in ('NA', 'SA', 'EU', 'AF', 'AS'):
            G = [i for i in L if CONT[i] == q]
            if y > 874: break
            big(s, CNAME[q], 28, y + 29, 21, COL[q])
            mid(s, f"{len(G)} countr{'y' if len(G) == 1 else 'ies'}", 374, y + 28.5, 15.5, nav.SECOND, 'semibold', align='right'); y += HD
            for j, i in enumerate(G):
                if y > 874: break
                a, b = R if j == 0 else 7, R if j == len(G) - 1 else 7
                bar(s, y, i, rrect(X, y, W, BAR, (a, a, b, b))); P.append((y, i)); y += BAR + IN
            y += 8
        for yy, i in P: bar_sticker(s, yy, i)
    fade(s, g, 828, 866); save(s, OUT + '05-by-continent.png')


if __name__ == '__main__': main()
