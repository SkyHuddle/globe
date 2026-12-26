"""The Passport tab as a real booklet, open at its identity page.  python3 /home/user/v2/screens9/p3_booklet_open.py [out.png]"""
import sys, os; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9']
import math, numpy as np
from p3_booklet_cover import *
from p3_booklet_cover import dark
import p1_02_collection as C
from passport.data import VISITS, STATES, IDENTITY
from passport.util import NAMES, CACHE, tw, fit_font

OUT = '/home/user/v2/out/v9/v3/passport3/03-booklet-open.png'
X, Y, W, H = 18, 119, 362, 583; L, R = X + 24, X + W - 16                       # the page; its text column
SOFT, LINE = 0xFF5E584B, T.mix(CREAM, INK, .16)
assert len(STATES) == 23 and IDENTITY['record_begins'] == '2014-06-14'
CN = dict(NA=('North', 'America'), SA=('South', 'America'), EU=('Europe',), AF=('Africa',), AS=('Asia',))
FIELDS = [('Name', 'Skyler'), ('Home', 'Chicago'), ('Travelling since', 'June 2014'), ('States', '23 of 50'), ('Cities', '164'), ('Continents', '5 of 7')]
MON = C.MON

def mono(size, wdth=100, wght=600):
    p = f'{CACHE}/Martian-{wdth}-{wght}.ttf'
    if not os.path.exists(p):
        from fontTools.ttLib import TTFont
        from fontTools.varLib import instancer
        instancer.instantiateVariableFont(TTFont('/home/user/v2/fonts/ofl_martianmono_MartianMono[wdth,wght].ttf'), dict(wdth=wdth, wght=wght)).save(p)
    f = skia.Font(skia.Typeface.MakeFromFile(p), size); f.setSubpixel(True); f.setLinearMetrics(True); f.setHinting(skia.FontHinting.kNone); f.setEdging(skia.Font.Edging.kAntiAlias); return f

def pattern(c, cx, cy):
    """Security print, flat: one waved ring repeated outwards."""
    t = np.linspace(0, 2 * math.pi, 361)
    for k in range(9, 62):
        r = k * 6.4; q = r + 7 * np.sin(12 * t + k * .16); p = skia.Path()
        p.addPoly([skia.Point(float(cx + a * math.cos(b)), float(cy + a * math.sin(b))) for a, b in zip(q, t)], True); c.drawPath(p, paint(T.mix(CREAM, COVER, .085), stroke=.8))

def portrait(s, x, y, w, h):
    """Where a passport has your photo: the poster in small. Belts are the 19 countries by continent, true shares."""
    c = s.c; c.save(); c.clipPath(rrect(x, y, w, h, 12), True); yy = y
    for q, n in SHARE: c.drawRect(skia.Rect.MakeLTRB(x, yy, x + w, yy + h * n / 19 + 1), paint(COL[q])); yy += h * n / 19
    c.restore(); f = size_to('19', w - 22, 78, 800); b = ink_bounds('1', f); base = y + 13 + b.height(); put(s, '19', x + 11, base, f, INK)
    f2 = size_to('countries', w - 22, 105, 750); put(s, 'countries', x + 11, base + 29, f2, INK); print('19', f.getSize(), 'countries', f2.getSize(), 'base', base + 29, 'of', y + h)
    for q, _ in SHARE: ratio('ink on ' + q, INK, COL[q])

def chips(s, y):
    """Number on its colour, name beside or under."""
    g = 6; w = (R - L - 4 * g) / 5
    for i, (q, n) in enumerate(SHARE):
        x = L + i * (w + g); s.c.drawPath(rrect(x, y, w, 30, 8), paint(COL[q])); put(s, str(n), x + w / 2, y + 15 + 19 * CAP / 2, font(19, 105, 800), INK, 'c')
        for k, t in enumerate(CN[q]): put(s, t, x + w / 2, y + 44 + 13 * k, font(12, 95, 600), INK, 'c')

def when(iso, k=0):
    v = VISITS[iso]; d = v['first_date'] if k == 0 else v['returns'][k - 1]['date']; return f'{int(d[8:])} {MON[int(d[5:7]) - 1]} {d[:4]}'

def arc_text(c, t, r, f, col, mid, inside=False):
    """Letters round a circle, centred on angle mid (degrees, 0 = top)."""
    w = [f.measureText(ch) + .6 for ch in t]; a = -sum(w) / 2
    for ch, k in zip(t, w):
        th = (a + k / 2) / r * (-1 if inside else 1); c.save(); c.rotate(mid + math.degrees(th)); c.translate(0, r if inside else -r)
        c.drawString(ch, -(k - .6) / 2, f.getSize() * CAP if inside else 0, f, paint(col)); c.restore(); a += k

def ink_ring(s, cx, cy, rot, city, day, col, r=41):
    c = s.c; c.save(); c.translate(cx, cy); c.rotate(rot); c.drawCircle(0, 0, r, paint(col, stroke=2.6)); c.drawCircle(0, 0, r - 5, paint(col, stroke=1))
    d, m, y = day.split(); f = font(12.5, 90, 800)
    f1 = fit_font(city, 2 * r - 31, 13, wght=800, lo=75, hi=115); put(s, city, 0, -13, f1, col, 'c')
    c.drawRect(skia.Rect.MakeLTRB(-r + 5, -8, r - 5, 10), paint(col)); put(s, f'{d} {m}', 0, 6, font(14, 105, 800), CREAM, 'c'); put(s, y, 0, 24, font(14, 105, 800), col, 'c'); c.restore()

def ink_box(s, cx, cy, rot, city, day, col, w=112, h=44):
    c = s.c; c.save(); c.translate(cx, cy); c.rotate(rot); c.drawPath(rrect(-w / 2, -h / 2, w, h, 7), paint(col, stroke=2.6))
    put(s, city, 0, -4, fit_font(city, w - 18, 16, wght=800, hi=125), col, 'c'); put(s, day, 0, 14, font(13.5, 95, 750), col, 'c'); c.restore()

def main(out=OUT):
    s = Screen(bg=GROUND); c = s.c; title(s)
    cov = rrect(X - 8, Y - 5, W + 21, H + 10, 17); shadow(s, cov, dy=14, blur=20, alpha=.75); c.drawPath(cov, paint(COVER))      # the cover, lying open under the pages
    for k in range(4): o = 8 - k * 2; c.drawPath(rrect(X, Y, W + o, H, (4, 14, 14, 4)), paint(CREAM if k % 2 else T.mix(CREAM, INK, .3)))
    page = rrect(X, Y, W, H, (4, 14, 14, 4)); c.drawPath(page, paint(CREAM)); c.save(); c.clipPath(page, True); pattern(c, X + W * .56, Y + 440)
    hd = 42; c.drawRect(skia.Rect.MakeLTRB(L, Y + hd, R, Y + hd + 2), paint(COVER))
    c.drawRect(skia.Rect.MakeXYWH(X, Y, 9, H), paint(INK, .07)); c.drawRect(skia.Rect.MakeXYWH(X + 9, Y, 1, H), paint(INK, .16)); c.restore()   # the fold
    mid = Y + hd / 2 + 2; put(s, 'PASSPORT', L, mid + 18 * CAP / 2, font(18, 122.5, 800), COVER); c.drawCircle(R - 15, mid, 15, paint(COVER)); globe(s, R - 15, mid, 12, COVER, 1.2)
    ratio('header', COVER, CREAM)
    # identity: portrait left, fields right
    top = Y + hd + 14; pw, ph = 166, 208; portrait(s, L, top, pw, ph); fx = L + pw + 18; step = (ph - 27.5) / 5
    for i, (a, b) in enumerate(FIELDS):
        yy = top + 12 * CAP + i * step; put(s, a, fx, yy, font(12, 100, 550), SOFT); put(s, b, fx, yy + 18.4, font(17.5, 105, 750), INK)
    ratio('label', SOFT, CREAM); ratio('value', INK, CREAM)
    chips(s, top + ph + 12)
    # entries: ink first, stickers over it
    e = top + ph + 78; NA, EU, AF = 0xFFA3123A, 0xFF8A4300, 0xFF9A3B00
    ink_ring(s, 317, e + 51, 10, 'CHICAGO', when('USA'), COVER); ink_box(s, 198, e + 30, -6, 'LISBON', when('PRT', 2), 0xFF0B6B43)
    ink_box(s, 146, e + 142, 5, 'MEXICO CITY', when('MEX'), 0xFFA3123A)
    for q, k in (('blue ink', COVER), ('green ink', 0xFF0B6B43), ('red ink', 0xFFA3123A)): ratio(q, k, CREAM)
    C.country_sticker(s, 95, e + 62, 'JPN', tilt=-6, k=.96); C.country_sticker(s, 254, e + 116, 'PER', tilt=4, k=.94)
    # machine-readable lines
    a = 'P<SKYLER'; b = '19COUNTRIES<23STATES<164CITIES'; n = 38; f = mono(12, 100, 600); f.setSize(12 * (R - L) / f.measureText('0' * n)); print('mrz pt', f.getSize())
    for i, t in enumerate((a, b)): c.drawString(t.ljust(n, '<'), L, Y + H - 33 + i * 18, f, paint(INK))
    # where you are in the booklet
    py = Y + H + 25; f = font(13, 100, 700); wd = [18] + [6] * 8; x = 201 - (sum(wd) + 8 * 6) / 2
    for i, q in enumerate(wd): c.drawPath(rrect(x, py - 3, q, 6, 3), paint(WHITE if i == 0 else 0xFF6E6E78)); x += q + 6
    f, g = font(14, 100, 750), font(14, 100, 600); a, b = ink_bounds('1 of 9', f).width(), ink_bounds('Next: United States', g).width(); x = 201 - (a + b + 14) / 2
    put(s, '1 of 9', x, py + 26, f, WHITE); put(s, 'Next: United States', x + a + 14, py + 26, g, 0xFFC4C4CC); ratio('caption', 0xFFC4C4CC, GROUND); ratio('dots', 0xFF6E6E78, GROUND)
    s.changed(); nav3.tab_bar3(s, 2); add_button4(s); status_bar(s); home_indicator(s)
    print('contrast:', ', '.join(dict.fromkeys(P.RATIO))); print(s.save(out))

if __name__ == '__main__': main(*sys.argv[1:])
