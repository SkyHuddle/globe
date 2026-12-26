"""Passport, detailed pass, screen 1: the tab at rest.
python3 /home/user/v2/screens9/p1_01_passport.py [out.png]"""
import sys, os; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9']
import stickers
from kit import *
from kit import nav, nav3
from kit.nav4 import add_button4
import v3_02_passport_refined as P
from v3_02_passport_refined import (font, ink_bounds, put, size_to, px, ratio, NAMES, CONT, CAP, ORDER, COL, BANDS, TILES, STATES, VISITS,
                                    INK, GROUND, WHITE, M, BX, BW, LEFT, RIGHT, skia, country_shape, ring_path, date, MONTHS, frame_path, fit_map)
OUT = '/home/user/v2/out/v9/v3/passport/01-passport.png'
CNAME = dict(NA=('North', 'America'), SA=('South', 'America'), EU=('Europe',), AF=('Africa',), AS=('Asia',))

# ---------- 1. the countries poster ----------
TOP, ROW, BPAD, EDGE, NAME = 116, 14.33, 2, 5, 13.5               # block top; one line; air inside each band; extra at the block's ends; name size
NUMW, LABX, NUMWD = 204, 238, 82.5                              # numeral width; continent column; numeral font width
TILES = {**TILES, 'AK': (0, 7), 'HI': (1, 7)}                   # the two insets sit together bottom left, as on a paper map
STICK = [('mexico_city', 33, 229, 58, -6), ('reykjavik', 107, 263, 58, 5), ('lisbon', 251, 288.5, 53, 6), ('kyoto', 178, 402, 80, -5)]

def countries(s):
    c = s.c; H = 2 * EDGE + 19 * ROW + 5 * 2 * BPAD; f = font(NAME, 90, 650); lf = font(12.5, 80, 550)
    nx = RIGHT - max(ink_bounds(NAMES[i], f).width() for i in ORDER); y = TOP + EDGE; names = []
    c.save(); c.clipPath(rrect(BX, TOP, BW, H, 28), True)
    for k, q in enumerate(BANDS):
        L = [i for i in ORDER if CONT[i] == q]; y1 = y + len(L) * ROW + 2 * BPAD
        c.drawRect(skia.Rect.MakeLTRB(0, TOP if k == 0 else px(y), 402, TOP + H if k == 4 else px(y1)), paint(COL[q]))
        for n, i in enumerate(L):
            b = y + BPAD + (n + .5) * ROW + NAME * CAP / 2; put(s, NAMES[i], nx, b, f, INK); names.append(b)
            if n < len(CNAME[q]): put(s, CNAME[q][n], LABX, b, lf, INK)
        ratio('names on ' + q, INK, COL[q]); y = y1
    c.restore()
    cap = names[0] - NAME * CAP
    f = size_to('19', NUMW, NUMWD, 800); base = px(cap + ink_bounds('1', f).height()); put(s, '19', LEFT, base, f, INK)
    f2 = size_to('countries', NUMW + .8, 105, 750); b2 = base + 35.5; put(s, 'countries', LEFT, b2, f2, INK, hang=.8)
    f3 = size_to('164 cities on 5 of 7 continents', NUMW, 90, 600); b3 = b2 + 20.5; put(s, '164 cities on 5 of 7 continents', LEFT, b3, f3, INK)
    print(f'numeral {f.getSize():.0f} pt, countries {f2.getSize():.1f}, line {f3.getSize():.1f}; baselines {base:.0f} {b2:.0f} {b3:.0f}; names x {nx:.0f}; bottom {TOP + H:.1f}')
    return TOP + H

# ---------- 2. the states ----------
def us_states(s, y, th=22, g=3, pad=14):
    c = s.c; W = RIGHT - LEFT; t = (W - 10 * g) / 11; H = 2 * pad + 8 * th + 7 * g; coral = COL['NA']; top = y + pad
    c.drawPath(rrect(BX, y, BW, H, 28), paint(coral)); ratio('visited code', coral, INK); ratio('unvisited code', INK, coral)
    fv, fu = font(13, 95, 800), font(13, 87.5, 550)
    for code, (i, j) in TILES.items():
        X0, X1 = px(LEFT + i * (t + g)), px(LEFT + i * (t + g) + t); Y = px(top + j * (th + g)); w = X1 - X0; v = code in STATES
        if v: c.drawPath(rrect(X0, Y, w, th, 5), paint(INK))
        else: c.drawPath(rrect(X0 + .5, Y + .5, w - 1, th - 1, 4.5), paint(INK, .45, stroke=1))
        put(s, code, X0 + w / 2, Y + th / 2 + 13 * CAP / 2, fv if v else fu, coral if v else INK, 'c')
    b = px(top + 2 * th + g) - 6; f = font((b - top) / CAP, 100, 800); w = put(s, '23', LEFT, b, f, INK, hang=.4)     # one line, one baseline
    put(s, 'of 50 states', LEFT + w + 9, b, font(28, 105, 750), INK, hang=.4)
    return y + H

# ---------- 3. the collection: the place is a sticker, each visit is a date printed on it ----------
def shape(kind):
    p = skia.Path()
    if kind == 'arch':
        p.moveTo(-45, 42); p.lineTo(-45, -1); p.arcTo(skia.Rect.MakeLTRB(-45, -46, 45, 44), 180, 180, False); p.lineTo(45, 42); p.close()
    return p

SPEC = {  # frame; name lines (text, x, baseline, align, size); map box; date marks (x, y, tilt); all in points round the centre
    'PER': dict(w=104, h=92, names=[('Peru', -42, 36, 'l', 22)], box=(-43, -33, -11, 15), marks=[(17.5, -10.5, -4), (19.5, 7.5, 3)]),
    'MAR': dict(w=94, h=94, names=[('Morocco', 0, 3, 'c', 17)], box=(-20, -42, 20, -13), marks=[(-2, 14.5, -2), (1, 31, 2)]),
    'GBR': dict(w=136, h=92, names=[('United', -57, -21, 'l', 17), ('Kingdom', -57, -4, 'l', 17)], box=(24, -37, 58.5, 36), marks=[(-33.5, 11.5, 2), (-27, 29.5, -3)]),
    'BRA': dict(w=104, h=92, names=[('Brazil', -42, 36, 'l', 22)], box=(-43, -33, -11, 15), marks=[(17.5, -10.5, -4), (19.5, 7.5, 3)]),
    'MEX': dict(w=136, h=90, names=[('Mexico', -52, 34, 'l', 21)], box=(-40, -36, 34, 10), marks=[]),
    'ISL': dict(w=126, h=90, names=[('Iceland', -52, 34, 'l', 21)], box=(-46, -36, 30, 10), marks=[]),
}
def outline(iso, d):
    """The die line, d points outside the colour (negative = inside)."""
    q, sp = CONT[iso], SPEC[iso]; w, h = sp['w'] / 2 + d, sp['h'] / 2 + d
    if q == 'AF': return skia.Path().addCircle(0, 0, w)
    if q == 'SA':
        p = skia.Path(); r = 9 + d; top = skia.Rect.MakeLTRB(-w, -h, w, -h + 2 * w); p.moveTo(-w, -h + w); p.arcTo(top, 180, 180, False)
        p.lineTo(w, h - r); p.quadTo(w, h, w - r, h); p.lineTo(-w + r, h); p.quadTo(-w, h, -w, h - r); p.close(); return p
    if q == 'NA':
        p = skia.Path(); k = 20; p.addPoly([skia.Point(*a) for a in ((-w, 0), (-w + k, -h), (w - k, -h), (w, 0), (w - k, h), (-w + k, h))], True); return p
    return rrect(-w, -h, 2 * w, 2 * h, 11 + d)

def country_sticker(s, cx, cy, iso, rot=0.0, k=1.0):
    c, sp, col = s.c, SPEC[iso], COL[CONT[iso]]; v = VISITS[iso]; edge = 4
    c.save(); c.translate(cx, cy); c.rotate(rot); c.scale(k, k)
    die = outline(iso, 0); shadow(s, die, dy=2, blur=3, alpha=.45); c.drawPath(die, paint(WHITE)); c.drawPath(outline(iso, -edge), paint(col))
    shp = country_shape(iso, v['places']); q, ox, oy = fit_map(shp, sp['box'], outline(iso, -edge - 3)); land = ring_path(shp[0], q, ox, oy, .8)
    c.save(); c.translate(1.3, 1.1); c.drawPath(land, paint(T.mix(col, WHITE, .62))); c.restore()                     # second ink, printed a touch off the line
    pt = paint(INK, stroke=1.3); pt.setStrokeJoin(skia.Paint.kRound_Join); c.drawPath(land, pt)
    for t, x, y, al, z in sp['names']: put(s, t, x, y, font(z, 100, 800), INK, al)
    c.save(); c.clipPath(die, True)
    for (x, y, r), d in zip(sp['marks'], [v['first_date']] + [r['date'] for r in v['returns']]): visit_mark(s, x, y, r, d, col)
    c.restore(); c.restore(); ratio('sticker ' + iso, INK, col)

def visit_mark(s, x, y, r, iso_date, col):
    d = date(iso_date); t = f'{MONTHS[d.month - 1][:3]} {d.year}'; f = font(12, 80, 750); w = ink_bounds(t, f).width() + 8; c = s.c
    c.save(); c.translate(x, y); c.rotate(r); c.drawPath(rrect(-w / 2, -7.5, w, 15, 2.5), paint(INK)); put(s, t, 0, 12 * CAP / 2, f, col, 'c'); c.restore()

def main(out=OUT):
    os.makedirs(os.path.dirname(out), exist_ok=True); s = Screen(bg=GROUND)
    f = font(34, 112.5, 700); b = ink_bounds('Passport', f); s.c.drawString('Passport', M - b.left(), 82 + 34 * CAP / 2, f, paint(WHITE))
    y = countries(s); y1 = us_states(s, y + 8)
    for key, cx, cy, z, r in STICK: stickers.draw(s.c, key, cx, cy, z, tilt_deg=r)
    stickers.draw(s.c, 'chicago', 359, y1 - 35, 74, tilt_deg=6)
    lab = y1 + 28; put(s, 'Collection', M, lab, font(25, 112.5, 700), WHITE, hang=.5); m = lab + 59; print('states end', y1, 'heading', lab, 'row', m - 47, m + 47)
    for iso, cx, r in (('BRA', 68, 3), ('MEX', 185, -3), ('ISL', 322, 3)): country_sticker(s, cx, m + 110, iso, r)
    for iso, cx, r in (('PER', 68, -3), ('MAR', 184, 3), ('GBR', 317, -3)): country_sticker(s, cx, m, iso, r)
    P.edge_fade(s, 786, 838, .975); nav3.tab_bar3(s, 2); add_button4(s); status_bar(s); home_indicator(s)
    nav.report(); print('contrast:', ', '.join(dict.fromkeys(P.RATIO))); print(s.save(out))

if __name__ == '__main__': main(*sys.argv[1:])
