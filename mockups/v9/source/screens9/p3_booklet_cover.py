"""The Passport tab as a real booklet, closed.  python3 /home/user/v2/screens9/p3_booklet_cover.py [out.png] [cover hex]"""
import sys, os; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9']
import math, stickers
from kit import *
from kit import nav3
from kit.nav4 import add_button4
import v3_02_passport_refined as P
from v3_02_passport_refined import font, ink_bounds, put, size_to, ratio, CAP, INK, GROUND, WHITE, M, COL, BANDS, CONT, ORDER, skia
from screens.r3_01_map import counts

OUT = '/home/user/v2/out/v9/v3/passport3/02-booklet-cover.png'
COVER, CREAM, QUIET = 0xFF2838B4, 0xFFF6F1E7, 0xFFA3A3AD
SHARE = [(q, sum(CONT[i] == q for i in ORDER)) for q in BANDS]; assert [n for _, n in SHARE] == [5, 3, 9, 1, 1]
dark = lambda c, t: T.mix(c, 0xFF000000, t)
STICK = [('mexico_city', 50, 266, 84, -9), ('lisbon', 350, 404, 84, 8), ('kyoto', 70, 508, 102, -7)]


def title(s, t='Passport'):
    f = font(34, 112.5, 700); s.c.drawString(t, M - ink_bounds(t, f).left(), 82 + 34 * CAP / 2, f, paint(WHITE)); ratio('title', WHITE, GROUND)

def globe(s, cx, cy, r, gap, w):
    """The app's emblem: a globe whose belts are the continents, each as deep as its share of the 19 countries (the poster's bands)."""
    c = s.c; c.save(); q = skia.Path(); q.addCircle(cx, cy, r); c.clipPath(q, True); y = cy - r; cuts = []
    for i, (k, n) in enumerate(SHARE):
        h = 2 * r * (n + 1.1) / (19 + 1.1 * 5); c.drawRect(skia.Rect.MakeLTRB(cx - r, y, cx + r, y + h + (.5 if i < 4 else 2)), paint(COL[k])); y += h
        if i < 4: cuts.append(y)
    p = paint(gap, stroke=w)
    for v in cuts: c.drawLine(cx - r, v, cx + r, v, p)
    c.drawLine(cx, cy - r, cx, cy + r, p)
    c.drawOval(skia.Rect.MakeLTRB(cx - r * .54, cy - r - w * .2, cx + r * .54, cy + r + w * .2), p); c.restore()

def spaced(s, t, cx, y, f, col, tr):
    w = [f.measureText(ch) + tr for ch in t]; x = cx - (sum(w) - tr) / 2
    for ch, a in zip(t, w): s.c.drawString(ch, x, y, f, paint(col)); x += a

def booklet(s, x, y, w, h, col, r=14, d=9):
    """Closed, seen a touch from the lower right: back cover, the block of pages, front cover, hinge."""
    c = s.c; back = rrect(x + d, y + d, w, h, r); shadow(s, back, dy=16, blur=22, alpha=.75)
    c.drawPath(back, paint(dark(col, .42)))
    for k in range(5):                                             # leaves, bottom one first
        o = d - 1.8 - k * 1.25; c.drawPath(rrect(x + o, y + o, w - 2, h - 2, r - 1), paint(CREAM if k % 2 == 0 else T.mix(CREAM, INK, .28)))
    front = rrect(x, y, w, h, r); c.drawPath(front, paint(col))
    c.save(); c.clipPath(front, True); c.drawRect(skia.Rect.MakeXYWH(x, y, 19, h), paint(dark(col, .24)))
    c.drawRect(skia.Rect.MakeXYWH(x + 19, y, 1.4, h), paint(dark(col, .45))); c.restore()

def main(out=OUT, col=COVER):
    col = int(str(col), 16) if isinstance(col, str) else col; os.makedirs(os.path.dirname(out), exist_ok=True)
    s = Screen(bg=GROUND); title(s); w, h = 322, 458; x, y = 201 - w / 2 - 4, 117; booklet(s, x, y, w, h, col)
    cx = x + (w + 20) / 2; f = size_to('PASSPORT', 236, 122, 800); put(s, 'PASSPORT', cx, y + 66, f, WHITE, 'c')
    globe(s, cx, y + 234, 90, col, 4.5)
    spaced(s, 'SKYLER', cx, y + h - 44, font(20, 118, 700), WHITE, 3.2)
    ratio('cover words', WHITE, col); ratio('cover on ground', col, GROUND)
    for q, _ in SHARE: ratio('globe ' + q, COL[q], col)
    for k, a, b, z, r in STICK: stickers.draw(s.c, k, a, b, z, tilt_deg=r)
    s.changed(); s.c.save(); s.c.translate(0, 559); counts(s); s.c.restore()
    f = font(13, 100, 600); put(s, 'Tap to open', 201, 722, f, QUIET, 'c'); ratio('hint', QUIET, GROUND)
    nav3.tab_bar3(s, 2); add_button4(s); status_bar(s); home_indicator(s)
    print('contrast:', ', '.join(dict.fromkeys(P.RATIO))); print(s.save(out))

if __name__ == '__main__': main(*sys.argv[1:])
