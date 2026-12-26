"""Places tab 5: the same bars by continent, one joined block per continent under its label.  python3 t_places_tab_5.py"""
from t_places_tab_common import *


def main():
    s = ground(); header(s, 'By continent'); L = order(); P = []; IN = 2; n = 5; HD = (CUT - TOP + 6 - 16 - (n + 1) * (BH + IN) + IN) / 2; print('label', HD); y = TOP - 6
    for q in ('NA', 'SA', 'EU', 'AF', 'AS'):
        G = [i for i in L if CONT[i] == q]
        if y > 874: break
        big(s, CNAME[q], TX, y + HD - 13, 22, COL[q]); mid(s, f"{len(G)} countr{'y' if len(G) == 1 else 'ies'}", 382, y + HD - 13.5, 16, SECOND, 'semibold', align='right'); y += HD
        for j, i in enumerate(G):
            if y > 874: break
            a, b = R if j == 0 else 7, R if j == len(G) - 1 else 7
            bar(s, y, i, rrect(X, y, W, BH, (a, a, b, b))); P.append((y, i)); y += BH + IN
        y += 16 - IN
    print(P)
    for yy, i in P: bar_sticker(s, yy, i)
    finish(s, '05-by-continent.png')


if __name__ == '__main__': main()
