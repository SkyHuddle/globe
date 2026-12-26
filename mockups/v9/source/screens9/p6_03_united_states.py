"""Passport booklet, page 3 of 3: United States, the states map as small "Real vinyl" stickers on the warm white page.
python3 /home/user/v2/screens9/p6_03_united_states.py [out.png] [map-crop.png] [plain]        plain: without the ink outline, for comparison
The sticker language is stickers2/style_b.py's: ink line, flat fill, white contour-cut border, thickness at the lower edge, two sheen bands, contact shadow.
Shapes, cleaning and offsets come from p3_states.py; the frame, stamps and footer from p4_booklet_common.py."""
import sys, os; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9']
from datetime import date, timedelta
import p3_states as Z                                     # imported first: it is told the page's scale before any shape is cut
from p4_booklet_common import *
import p1_03_states_map as S
from p2_passport_page import FILL, RCOL, FIRST, STATES
from passport.data import STATE_VISITS
from scenes.world_data import cities
from PIL import Image

OUT, CROP = '/home/user/v2/out/v9/v3/booklet3/03-page-united-states.png', '/home/user/v2/out/v9/v3/booklet3/03-map-crop.png'
Z.K = K = .336; Q_ = K / .332                      # map scale; Q_ is the scale against the map the hand-set points were read from
MX, MY = 42 + 2.2 - 18.2 * K, 346                         # where the atlas origin sits: California's cut edge stands on the margin
OUTW, IN, LINEW = 1.7, .2, .95                          # white runs OUTW past the border; the print stops IN inside it; ink LINEW wide inside that
CLOSE = 1.6                                               # the knife does not follow inlets narrower than twice this
FINE, FINEW = ('NJ', 'MA'), .7                           # too small for the full line
OUTLINE = True
VINK, THICK = 0xFF1C1B3A, 0xFFBCB6AF                      # style_b's ink, and the side of the vinyl seen along the lower edge
LINE, CODE_Q, LEAD = 0xFF8A8271, 0xFF6A6354, 0xFF8A8271   # empty outline, empty code, hairline to a chip
CW, CHH = 22, 15
COLX = R - CW / 2
CHIPS = dict(VT=(291, 12), NH=(317, 12), **{c: (COLX, 82 + 19.2 * i) for i, c in enumerate(('MA', 'RI', 'CT', 'NJ', 'DE', 'MD', 'WV'))})
# the lines run as one harness: out of the state, down a lane of its own in the Atlantic, across to the chip. lane x, y where it is reached
LANE = dict(RI=(339.3, 72), CT=(337.4, 77), NJ=(335.5, 90), DE=(333.7, 106), MD=(331.9, 111), WV=(330.1, 119))
ANCHOR = dict(RI=(907 * K, 184 * K), CT=(884 * K, 188 * K), DE=((322.1 - 37.86) * Q_, 88.5 * Q_), MD=((322.3 - 37.86) * Q_, 94.6 * Q_))

HAND = dict(NC=((310.8 - 37.86) * Q_, 117.6 * Q_))                        # codes seated by eye, atlas pt: the widest part of the state, under West Virginia's line
usa = [c for c in cities() if c['country'] == 'USA']; assert {c['state'] for c in usa} == set(STATES) and len(STATES) == 23
def day_at(v, first, place):
    """The date a place was reached: the trip's first date plus the nights before it, both from passport/data.py."""
    n = 0
    for p in v['places']:
        if p[3] == place: break
        n += p[2]
    d = date.fromisoformat(first) + timedelta(days=n); return f'{d.day} {MON[d.month - 1]} {d.year}'

S.code_font = lambda z, mar: font(z, 95 if mar >= .3 else 84 if mar >= .1 else 76, 780)
SIZES = ((16, 3), (15, 2.4), (14, 1.8), (13, 1.2), (12, .9), (12, .6), (12, .3), (12, .15), (12, .02))
def rounded(q): q.setStrokeJoin(skia.Paint.kRound_Join); q.setStrokeCap(skia.Paint.kRound_Cap); return q
def knife(rs, d, r=CLOSE):
    """The contour cut: the shape grown by d, its narrow inlets bridged."""
    q = Z.q_; m = Z.shrink(np.pad(Z.grow(np.pad(Z.mask(rs), 40), (d + r) * q), 1), r * q)[41:-41, 41:-41]
    f = Z.ndi.gaussian_filter(np.where(m, Z.ndi.distance_transform_edt(m) - .5, .5 - Z.ndi.distance_transform_edt(~m)).astype(np.float32), 2.4) + 1e-5
    return S.path_of([(p + .5) / q for p in Z.contours(f) if S.area(p) > 40])

def vinyl(c, edge, ink, fill, col, sheen=1.0):
    """One sticker, bottom up: shadow on the page, side of the sheet, white vinyl, ink, colour, laminate."""
    for dy, blur, al in ((2.3, 2.2, .22), (1.25, .8, .48)): c.save(); c.translate(.3, dy); c.drawPath(edge, paint(0xFF33211A, al, blur=blur)); c.restore()
    for dy in (.62, .31): c.save(); c.translate(dy * .3, dy); c.drawPath(edge, rounded(paint(THICK, stroke=.3))); c.drawPath(edge, paint(THICK)); c.restore()
    c.drawPath(edge, rounded(paint(0xFF5E4F2C, .38, stroke=.5))); c.drawPath(edge, paint(WHITE))
    if ink is not None: c.drawPath(ink, paint(VINK))
    c.drawPath(fill, paint(col)); b = edge.getBounds(); w, h = b.width(), b.height(); t = min(w, h)
    c.save(); c.clipPath(edge, True); x = b.left() + .26 * w; lean = .55
    for u, v, al in ((0, .26, .25), (.36, .44, .18)):                                # a wide band and a narrow one on one slant, off the upper left
        p = skia.Path(); u, v = u * t, v * t; p.addPoly([skia.Point(x + q + s_ * lean * h / 2, b.centerY() - s_ * h / 2) for q, s_ in ((u, 1), (v, 1), (v, -1), (u, -1))], True)
        c.drawPath(p, paint(WHITE, al * sheen))
    c.restore()

def chip(c, s, code, x, y):
    r = lambda g: rrect(x - CW / 2 - g, y - CHH / 2 - g, CW + 2 * g, CHH + 2 * g, 4.5 + g); v = code in STATES
    if v: vinyl(c, r(.6), r(-.7) if OUTLINE else None, r(-1.55) if OUTLINE else r(-1.0), FILL[code], .8)
    else: c.drawPath(r(-.5), paint(CREAM)); c.drawPath(r(-.5), paint(LINE, stroke=1.0))
    f = font(12, 90, 780 if v else 650); put(s, code, x, y + 12 * CAP / 2, f, INK if v else CODE_Q, 'c')

def leader(k, sh):
    x, cy = CHIPS[k]; cy += MY; a = (MX + ANCHOR[k][0], MY + ANCHOR[k][1]) if k in ANCHOR else Z.inner(sh[k]); p = skia.Path(); p.moveTo(*a)
    if k in ('VT', 'NH'): p.lineTo(x + (5 if k == 'VT' else 4), cy + CHH / 2)
    elif k == 'MA': p.lineTo(x - 1, cy - CHH / 2)
    else: u, v = LANE[k]; p.lineTo(u, v + MY); p.lineTo(u, cy - 2.5); p.quadTo(u, cy, u + 2.5, cy); p.lineTo(x - CW / 2, cy)
    return p, a

def usmap(s):
    c = s.c; base = Z.shapes(close=1.4, open_=.7, sig=.58, least=9); sh = {k: [r + (MX, MY) for r in v] for k, v in base.items()}; path = {k: S.path_of(v) for k, v in sh.items()}
    p = skia.Path()
    for k in path:
        if k not in STATES: p.addPath(path[k])
    c.drawPath(p, paint(CREAM)); c.drawPath(p, rounded(paint(LINE, stroke=.9)))        # the land is clear of the security print
    lead = {k: leader(k, sh) for k in CHIPS}
    for k, (q, a) in lead.items():
        c.drawPath(q, rounded(paint(LEAD, stroke=.8)))
        if k not in STATES and k not in ('CT', 'RI'): c.drawCircle(*a, 1.3, paint(LEAD))
    at = lambda k, d: S.path_of([r + (MX, MY) for r in Z.offset(base[k], d)]); mid = {k: np.concatenate(v).mean(0) for k, v in sh.items()}
    order = sorted(STATES, key=lambda k: (k in ('NJ', 'MA'), -mid[k][1])); lw = {k: LINEW if k not in FINE else FINEW for k in order}
    fill = {k: at(k, -IN - lw[k] * OUTLINE) for k in order}; S.EDGE, S.GROW = OUTW + IN + LINEW * OUTLINE, 0
    for k in order: 
        e = knife(base[k], OUTW); e.offset(MX, MY); ink = at(k, -IN); body = skia.Path(fill[k])
        if k == 'NY':                                          # Long Island is thinner than two ink lines: there the ink sits outside the shape and the green survives
            isle = skia.Path(); isle.addRect(skia.Rect.MakeLTRB(MX + 855 * K, MY + 190 * K, MX + 960 * K, MY + 260 * K)); cut = lambda d: skia.Op(at(k, d), isle, skia.PathOp.kIntersect_PathOp)
            ink, body = skia.Op(ink, cut(.45), skia.PathOp.kUnion_PathOp), skia.Op(body, cut(-.12), skia.PathOp.kUnion_PathOp)
        vinyl(c, e, ink if OUTLINE else None, body, FILL[k])
    for k in ('CT', 'RI'): c.drawCircle(*lead[k][1], 1.9, paint(WHITE)); c.drawCircle(*lead[k][1], 1.3, paint(LEAD))        # all but hidden by Massachusetts and Long Island: their dots stay on top
    small = []; line = [q for k, (q, a) in lead.items()]
    for i, k in enumerate(order):
        if k in CHIPS: continue
        got = S.seat(fill[k], [fill[o] for o in order[i + 1:]], k, SIZES)
        if not got: small.append(k); continue
        g, x, yy = got; put(s, k, x, yy + g.getSize() * CAP / 2, g, INK, 'c'); print(k, g.getSize(), end='  ')
    for k in path:
        if k in STATES or k in CHIPS: continue
        if k == 'HI': a = np.concatenate(sh[k]); put(s, k, a[:, 0].min() + 12, a[:, 1].max() - 1, font(12, 90, 600), CODE_Q, 'c'); continue
        if k in HAND: x, yy = HAND[k]; put(s, k, MX + x, MY + yy + 12 * CAP / 2, font(12, 75, 600), CODE_Q, 'c'); continue
        got = S.seat(path[k], [fill[o] for o in order] + line, k, ((12, 1.6), (12, .9), (12, .5), (12, .2), (12, .02)))
        if not got: small.append(k); continue
        g, x, yy = got; put(s, k, x, yy + 12 * CAP / 2, font(12, {'95': 90, '84': 82.5}.get(str(Z.wd(g, k)), 75), 600), CODE_Q, 'c')
    print('\nno room:', small)
    for k, (x, y) in CHIPS.items(): chip(c, s, k, x, y + MY)
    ratio('ink outline on white', VINK, WHITE); ratio('quiet code', CODE_Q, CREAM); ratio('empty outline', LINE, CREAM); ratio('leader', LEAD, CREAM)
    for r, v in RCOL.items(): ratio('code on ' + r, INK, v); ratio('ink line on ' + r, VINK, v)

def legend(s, y):
    f = font(13, 100, 600); d = 11; w = [d + 6 + ink_bounds(r, f).width() for r in RCOL]; g = (R - L - sum(w)) / 3; x = L
    for (r, col), k in zip(RCOL.items(), w):
        s.c.drawCircle(x + d / 2, y - 13 * CAP / 2, d / 2, paint(col)); put(s, r, x + d + 6, y, f, INK); x += k + g

def main(out=OUT, crop=CROP, plain=None):
    global OUTLINE; OUTLINE = plain is None
    s = new_screen(); x0, y0, x1, y1 = page_frame(s, 3, total=3); assert (x0, x1) == (L, R)
    title_line(s, 'United States'); put(s, f'{len(usa)} cities across all 4 regions', L, y0 + 42, font(14, 100, 600), SOFT)
    f = font(98, 100, 800); base = px(y0 + 60 + ink_bounds('2', f).height()); nw = put(s, '23', L, base, f, INK, hang=.8); x2 = L + nw + 12
    put(s, 'states', x2, base, size_to('states', R - x2, 112.5, 750), INK, hang=.4); put(s, 'of 50', x2, base - ink_bounds('23', f).height() + 27 * CAP + 1.2, font(27, 108, 700), INK, hang=.4)
    legend(s, base + 26); usmap(s); b = MY + 605 * K
    put(s, FIRST, L, b + 26, font(14, 100, 600), SOFT); ratio('text', INK, CREAM); ratio('quiet text', SOFT, CREAM)
    ut, us = STATE_VISITS['UT'], VISITS['USA']
    entry_stamp(s, 108, 628, 'Salt Lake City', day_at(ut, ut['first_date'], 'Salt Lake City'), 'red', tilt=-4, w=126)
    entry_stamp(s, 306, 653, 'Milwaukee', day_at(us, us['first_date'], 'Milwaukee'), 'green', tilt=-5, w=112)
    entry_stamp(s, 209, 640, 'Madison', day_at(us, us['first_date'], 'Madison'), 'blue', 'ring', 9)
    print('base', base, 'map bottom', b); finish(s, out)
    im = Image.open(out).convert('RGB'); im.crop(tuple(round(v * 3) for v in (30, MY - 6, 376, b + 6))).save(crop)

def px(v): return round(v * 3) / 3
if __name__ == '__main__': main(*sys.argv[1:])
