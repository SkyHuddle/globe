"""Round 2, screen 3: Passport with a screen title like Places; the countries poster is a normal rounded block under it.
python3 /home/user/v2/screens9/r2_03_passport.py [out.png]"""
import sys, os; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9']
import stickers
from kit import *
from kit import nav, nav3
import v3_02_passport_refined as P
from v3_02_passport_refined import (font, ink_bounds, put, size_to, px, NAMES, CONT, CAP, ORDER, COL, BANDS,
                                    INK, GROUND, WHITE, M, BX, BW, LEFT, RIGHT, skia)
TOP, ROW, PT, PB, NAME, WIDE = 116, 14.5, 7, 4, 13, 219          # block top as on Places; row; pads; name size; numeral width


def add(s):
    try: from kit.nav4 import add_button4
    except ImportError:
        x, y, d = nav3.ADD; nav.dark_glass(s, x, y, d, d); cx, cy = x + d / 2, y + d / 2
        q = paint(WHITE, stroke=3.3); q.setStrokeCap(skia.Paint.kRound_Cap)
        s.c.drawLine(cx - 10.6, cy, cx + 10.6, cy, q); s.c.drawLine(cx, cy - 10.6, cx, cy + 10.6, q); s.changed(); return 'fallback'
    add_button4(s); return 'nav4'


def countries(s):
    c = s.c; H = PT + 19 * ROW + PB; y = TOP + PT; f = font(NAME, 95, 650)
    nx = RIGHT - max(ink_bounds(NAMES[i], f).width() for i in ORDER)
    c.save(); c.clipPath(rrect(BX, TOP, BW, H, 28), True)
    for k, q in enumerate(BANDS):
        L = [i for i in ORDER if CONT[i] == q]
        c.drawRect(skia.Rect.MakeLTRB(0, TOP if k == 0 else px(y), 402, TOP + H if k == 4 else px(y + len(L) * ROW)), paint(COL[q]))
        for i in L: put(s, NAMES[i], nx, y + ROW / 2 + NAME * CAP / 2, f, INK); y += ROW
    c.restore()
    cap = TOP + PT + (ROW - NAME * CAP) / 2 + 2
    f = size_to('19', WIDE, 98, 800); base = px(cap + ink_bounds('1', f).height()); put(s, '19', LEFT, base, f, INK)
    f2 = size_to('countries', WIDE + .8, 112.5, 750); b2 = base + 42.5; put(s, 'countries', LEFT, b2, f2, INK, hang=.8)
    text(s, '164 cities on 5 of 7 continents', LEFT, b2 + 22, size=15.7, weight='medium', color=INK)
    print(f'numeral {f.getSize():.0f} pt, baselines {base:.0f} {b2:.0f} {b2 + 22:.0f}, names x {nx:.0f}, bottom {TOP + H}')
    return TOP + H


def main(out='/home/user/v2/out/v9/v3/round2/03-passport.png'):
    os.makedirs(os.path.dirname(out), exist_ok=True); s = Screen(bg=GROUND)
    f = font(34, 112.5, 700); b = ink_bounds('Passport', f)
    s.c.drawString('Passport', M - b.left(), 82 + 34 * CAP / 2, f, paint(WHITE))       # as the Places title
    y = countries(s); y1 = P.us_states(s, y + 8, 24)
    stickers.draw(s.c, 'kyoto', 246, y - 4, 58, tilt_deg=7); stickers.draw(s.c, 'chicago', 357.5, y1 - 34, 72, tilt_deg=6)
    lab = y1 + 29; put(s, 'Stamps', M, lab, font(25, 112.5, 700), WHITE, hang=.5); m = lab + 59; print('states end', y1, 'stamps', lab)
    for iso, cx, dy, k, r in (('ISL', 78, 113, .86, 3), ('MEX', 216, 111, .86, -4), ('JPN', 338, 117, .86, 5),
                              ('PER', 58, 0, .76, -3), ('MAR', 175, 0, .84, 4), ('GBR', 317, -1, .92, -4)): P.stamp(s, cx, m + dy, iso, k, r)
    P.edge_fade(s, 768, 832); nav3.tab_bar3(s, 2); print('add:', add(s))
    status_bar(s); home_indicator(s); print(s.save(out))


if __name__ == '__main__': main(*sys.argv[1:])
