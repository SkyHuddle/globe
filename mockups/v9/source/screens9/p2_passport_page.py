"""The Passport tab as one scrolling page: countries poster, states sticker map, collection. Three windows of it get the chrome.
python3 /home/user/v2/screens9/p2_passport_page.py [outdir]"""
import sys, os; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9']
import numpy as np, skia
from PIL import Image
import stickers
from kit import *
from kit import nav, nav3
from kit.nav4 import add_button4
from passport.data import STATES, VISITS
import v3_02_passport_refined as P
import p1_01_passport as A
import p1_02_collection as C
import p1_03_states_map as S
from v3_02_passport_refined import font, ink_bounds, put, size_to, px, ratio, CAP, INK, GROUND, WHITE, M, BX, BW, LEFT, RIGHT

OUT = '/home/user/v2/out/v9/v3/passport2'
GAP = 8                                                  # between colour blocks
HEAD, HCAP, UNDER = 22, 25 * CAP, 19                     # clear space above a heading, its cap height, clear space under it
# ---------- colour = the four US Census regions ----------
REGION = dict(West='WA OR CA NV ID MT WY UT CO AZ NM AK HI', Midwest='ND SD NE KS MN IA MO WI IL IN MI OH',
              South='TX OK AR LA MS AL TN KY WV VA NC SC GA FL MD DE DC', Northeast='ME NH VT MA RI CT NY NJ PA')
RCOL = dict(West=0xFF9B8CFF, Midwest=0xFFFFC53D, South=0xFFFF6A5A, Northeast=0xFF34D17F)
OF = {c: r for r, l in REGION.items() for c in l.split()}; assert len(OF) == 51 and set(STATES) <= set(OF)
FILL = {c: RCOL[OF[c]] for c in STATES}
B = dict(S.BOARD['dark'], num=WHITE, shadow=.85)          # the numeral is white: every colour on this board is now a region
FIRST = 'First state: Illinois, June 2014'               # passport/data.py: the record begins 2014-06-14 in Chicago
assert VISITS['USA']['first_date'] == '2014-06-14' and VISITS['USA']['first_city'] == 'Chicago'

CLOSE = dict(TX=.8, WA=.95, LA=.85, MI=.8, MA=.7, FL=.75)     # sounds, deltas and lagoons that would leave white crumbs at this size
def stick(s, p, col, tag=''):
    """As p1_03, with a tighter, darker shadow so that two stickers of one colour part."""
    p = S.swell(p, CLOSE.get(tag, S.GROW)); c = s.c; e = S.EDGE
    def fat(q): q.setStyle(skia.Paint.kStrokeAndFill_Style); q.setStrokeWidth(2 * e); q.setStrokeJoin(skia.Paint.kRound_Join); return q
    c.save(); c.translate(0, 1.2); c.drawPath(p, fat(paint(0xFF000000, B['shadow'], blur=1.4))); c.restore()
    c.drawPath(p, fat(paint(WHITE))); c.drawPath(p, paint(col))

def legend(s, y):
    f = font(13, 100, 600); x = LEFT; d = 10
    for r, col in RCOL.items():
        s.c.drawCircle(x + d / 2, y - 13 * CAP / 2, d / 2, paint(col)); x += d + 6; x += put(s, r, x, y, f, B['quiet']) + 18
    print(f'legend ends x {x - 18:.0f}')

def states_block(s, y):
    c = s.c; k = 366 / 960; mx, top = 18, y + 142; H = 486
    c.drawPath(rrect(BX, y, BW, H, 28), paint(B['bg']))
    f = font(108, 100, 800); base = px(y + 22 + ink_bounds('2', f).height()); nw = put(s, '23', LEFT, base, f, B['num'], hang=.8)
    x2 = LEFT + nw + 13; put(s, 'states', x2, base, size_to('states', RIGHT - x2, 112.5, 750), B['word'], hang=.4)
    put(s, 'of 50', x2, base - ink_bounds('23', f).height() + 30 * CAP + 1.4, font(30, 108, 700), B['word'], hang=.4)
    legend(s, base + 27)
    S.outline(s, k, mx, top, B)
    order = sorted(STATES, key=lambda q: (q == 'NY', -max(map(S.area, S.rings(q, k)))) if q not in ('NJ', 'MA') else (2, 0))
    laid = [(q, *S.lay([r + (mx, top) for r in S.rings(q, k, tol=.5, least=12)], q)) for q in order]
    for code, p, _ in laid: stick(s, p, FILL[code], code)
    for i, (code, p, rot) in enumerate(laid):
        at = S.seat(p, [o[1] for o in laid[i + 1:]], code, ((16, 3), (15, 2.4), (14, 1.8), (13, 1.3), (12, .9), (12, .4 + 1e-6), (12, .2)))
        if not at: print(code, 'no code', end='  '); continue
        f, x, yy = at; z = f.getSize(); c.save(); c.translate(x, yy); c.rotate(rot); put(s, code, 0, z * CAP / 2, f, INK, 'c'); c.restore()
    ry = y + 399; step = (RIGHT - LEFT) / len(S.SMALL); kk = k * 1.3
    for i, code in enumerate(S.SMALL):
        a = np.concatenate(S.rings(code, 1)); w = np.ptp(a[:, 0]); q = min(kk * dict(RI=1.9, DE=1.9, CT=1.3, NJ=1.18).get(code, 1), 40 / w)
        rs = S.rings(code, q, tol=dict(RI=1.0, MD=1.5).get(code, .5), least=60); a = np.concatenate(rs); cx = LEFT + step * (i + .5); v = code in STATES
        rs = [r - (a.min(0) + a.max(0)) / 2 + (cx, ry) for r in rs]
        if v: stick(s, S.lay(rs, code, False)[0], FILL[code], code)
        else: c.drawPath(S.path_of(rs), paint(B['line'], stroke=1.0))
        put(s, code, cx, ry + 34, font(13, 95, 780 if v else 600), B['word'] if v else B['quiet'], 'c')
    put(s, FIRST, LEFT, y + H - 20, font(14, 100, 600), B['quiet'])
    ratio('lock-up', WHITE, B['bg']); ratio('quiet text', B['quiet'], B['bg']); ratio('quiet outline', B['line'], B['bg'])
    for r, q in RCOL.items(): ratio('code on ' + r, INK, q); ratio(r + ' dot', q, B['bg'])
    return y + H

# ---------- the collection: every country, newest visit first, home ahead of all; y from the first row's centre ----------
SHEET = [('USA', 0, 0), ('PER', 1, -2), ('MAR', 2, 1), ('GBR', 0, 134), ('BRA', 1, 133), ('MEX', 2, 135), ('ISL', 0, 268), ('PRT', 1, 269), ('BHS', 2, 269),
         ('CRI', 0, 402), ('lisbon', 1, 384), ('JPN', 2, 403), ('GRC', 0, 537), ('DEU', 1, 500), ('kyoto', 2, 520),
         ('COL', 1, 635), ('NLD', 2, 636), ('ESP', 0, 671), ('FRA', 1, 770), ('ITA', 2, 771), ('CAN', 0, 805)]
assert {i for i, *_ in SHEET if i.isupper()} == set(VISITS)
def collection(s, y):
    for i, col, dy in SHEET:
        if i.islower(): stickers.draw(s.c, i, C.X[col] + (4 if col == 1 else -3), y + dy, 88, tilt_deg=6 if col == 1 else -5)
        else: C.country_sticker(s, C.X[col], y + dy, i)
    return y + max(d for *_, d in SHEET) + 62

STICK = [('mexico_city', 33, 229, 58, -6), ('reykjavik', 107, 263, 58, 5), ('lisbon', 251, 288.5, 53, 6), ('kyoto', 178, 397.5, 74, -5)]

def page(h=2040):
    s = Screen(h=h, bg=GROUND); f = font(34, 112.5, 700); b = ink_bounds('Passport', f); s.c.drawString('Passport', M - b.left(), 82 + 34 * CAP / 2, f, paint(WHITE))
    y0 = px(A.countries(s)) + GAP; y1 = states_block(s, y0)
    for key, cx, cy, z, r in STICK: stickers.draw(s.c, key, cx, cy, z, tilt_deg=r)
    stickers.draw(s.c, 'chicago', 355, y1 - 9, 62, tilt_deg=6)
    lab = px(y1 + HEAD + HCAP); put(s, 'Collection', M, lab, font(25, 112.5, 700), WHITE, hang=.5); ratio('heading', WHITE, GROUND)
    end = collection(s, lab + UNDER + 60); print('block', y0, y1, 'heading', lab, 'last sticker', end); return s, y0, y1, end

def top_fade(s):
    n = 20; cols = [T.rgba(GROUND, 1 - (lambda t: t * t * (3 - 2 * t))(i / n)) for i in range(n + 1)]
    sh = skia.GradientShader.MakeLinear([skia.Point(0, 56), skia.Point(0, 63)], cols)
    s.c.drawRect(skia.Rect.MakeLTRB(0, 0, 402, 64), skia.Paint(Shader=sh, Dither=True)); s.changed()

def view(pg, off, out):
    s = Screen(bg=GROUND); o = round(off * 3); s.blit(pg.snapshot()[o:o + 2622])
    P.edge_fade(s, 768, 832)
    if off: top_fade(s)
    nav3.tab_bar3(s, 2); add_button4(s); status_bar(s); home_indicator(s); print(f'offset {o / 3:.2f}', s.save(out)); nav.report()

def main(out=OUT):
    os.makedirs(out, exist_ok=True); H = 2040; s, y0, y1, end = page(H); full = round(end + 112); assert full <= H
    a = s.snapshot()[:full * 3, :, :3]; Image.fromarray(a.copy()).resize((804, full * 2), Image.LANCZOS).save(out + '/00-passport-page.png', optimize=True); print('page', full, 'pt')
    view(s, 0, out + '/01-passport-top.png'); view(s, y0 - 106.33, out + '/02-passport-states.png'); view(s, y1 - 104, out + '/03-passport-collection.png')
    print('contrast:', ', '.join(dict.fromkeys(P.RATIO)))
if __name__ == '__main__': main(*sys.argv[1:])
