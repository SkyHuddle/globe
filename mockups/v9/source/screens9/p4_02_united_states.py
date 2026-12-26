"""Passport booklet, page 2 of 8: United States, the states sticker map printed on the warm white page.
python3 /home/user/v2/screens9/p4_02_united_states.py [out.png] [map-crop.png]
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

OUT, CROP = '/home/user/v2/out/v9/v3/booklet/03-page-united-states.png', '/home/user/v2/out/v9/v3/booklet/03-map-crop.png'
Z.K = K = .332; Q_ = K / (356 / 960)                      # map scale; Q_ is the scale against the block the settings were tuned on
MX, MY = 42 + 1.9 - 18.2 * K, 340                         # where the atlas origin sits: California's cut edge stands on the margin
IN, OUTW = .40, 1.25                                      # as on the board: the fill stops inside the border, the white runs outside it
LINE, CODE_Q, LEAD = 0xFF8A8271, 0xFF6A6354, 0xFF8A8271   # empty outline, empty code, hairline to a chip
CW, CHH = 22, 15
COLX = R - CW / 2
CHIPS = dict(VT=(291, 12), NH=(317, 12), **{c: (COLX, 82 + 19.2 * i) for i, c in enumerate(('MA', 'RI', 'CT', 'NJ', 'DE', 'MD', 'WV'))})
# the lines run as one harness: out of the state, down a lane of its own in the Atlantic, across to the chip. lane x, y where it is reached
LANE = dict(RI=(338.4, 70), CT=(336.0, 74), NJ=(333.6, 88), DE=(331.2, 105), MD=(328.8, 110), WV=(326.4, 117))
ANCHOR = dict(RI=(906 * K, 181 * K), DE=(322.1 - MX, 88.5), MD=(322.3 - MX, 94.6))

HAND = dict(NC=(310.8 - MX, 117.6))                        # codes seated by eye, atlas pt: the widest part of the state, under West Virginia's line
usa = [c for c in cities() if c['country'] == 'USA']; assert {c['state'] for c in usa} == set(STATES) and len(STATES) == 23
def day_at(v, first, place):
    """The date a place was reached: the trip's first date plus the nights before it, both from passport/data.py."""
    n = 0
    for p in v['places']:
        if p[3] == place: break
        n += p[2]
    d = date.fromisoformat(first) + timedelta(days=n); return f'{d.day} {MON[d.month - 1]} {d.year}'

def rounded(q): q.setStrokeJoin(skia.Paint.kRound_Join); q.setStrokeCap(skia.Paint.kRound_Cap); return q
def die_cut(c, edge, fill, col):
    """White on warm white: a tight soft shadow lifts it, a hairline of the page's own brown draws the cut."""
    c.save(); c.translate(0, 1.3); c.drawPath(edge, paint(0xFF2A2008, .46, blur=1.5)); c.restore()
    c.drawPath(edge, rounded(paint(0xFF5E4F2C, .7, stroke=.9))); c.drawPath(edge, paint(WHITE)); c.drawPath(fill, paint(col))

def chip(c, s, code, x, y):
    r = lambda g: rrect(x - CW / 2 - g, y - CHH / 2 - g, CW + 2 * g, CHH + 2 * g, 4.5 + g); v = code in STATES
    if v: die_cut(c, r(0), r(-1.5), FILL[code])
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
        if k not in STATES: c.drawCircle(*a, 1.5, paint(LEAD))
    at = lambda k, d: S.path_of([r + (MX, MY) for r in Z.offset(base[k], d)]); mid = {k: np.concatenate(v).mean(0) for k, v in sh.items()}
    order = sorted(STATES, key=lambda k: (k in ('NJ', 'MA'), -mid[k][1])); fill = {k: at(k, -IN) for k in order}
    for k in order: die_cut(c, at(k, OUTW), fill[k], FILL[k])
    small = []; line = [q for k, (q, a) in lead.items()]
    for i, k in enumerate(order):
        if k in CHIPS: continue
        got = S.seat(fill[k], [fill[o] for o in order[i + 1:]], k, ((16, 3), (15, 2.4), (14, 1.8), (13, 1.3), (12, .9), (12, .4), (12, .2), (12, .02)))
        if not got: small.append(k); continue
        g, x, yy = got; put(s, k, x, yy + g.getSize() * CAP / 2, g, INK, 'c'); print(k, g.getSize(), end='  ')
    for k in path:
        if k in STATES or k in CHIPS: continue
        if k == 'HI': a = np.concatenate(sh[k]); put(s, k, a[:, 0].min() + 12, a[:, 1].max() - 1, font(12, 90, 600), CODE_Q, 'c'); continue
        if k in HAND: x, yy = HAND[k]; put(s, k, MX + x, MY + yy + 12 * CAP / 2, font(12, 75, 600), CODE_Q, 'c'); continue
        got = S.seat(path[k], [fill[o] for o in order] + line, k, ((12, 1.6), (12, .9), (12, .4), (12, .2), (12, .02)))
        if not got: small.append(k); continue
        g, x, yy = got; put(s, k, x, yy + 12 * CAP / 2, font(12, {'95': 90, '84': 82.5}.get(str(Z.wd(g, k)), 75), 600), CODE_Q, 'c')
    print('\nno room:', small)
    for k, (x, y) in CHIPS.items(): chip(c, s, k, x, y + MY)
    ratio('cut line on page', T.mix(CREAM, 0xFF5E4F2C, .7), CREAM); ratio('quiet code', CODE_Q, CREAM); ratio('empty outline', LINE, CREAM); ratio('leader', LEAD, CREAM)
    for r, v in RCOL.items(): ratio('code on ' + r, INK, v)

def legend(s, y):
    f = font(13, 100, 600); d = 11; w = [d + 6 + ink_bounds(r, f).width() for r in RCOL]; g = (R - L - sum(w)) / 3; x = L
    for (r, col), k in zip(RCOL.items(), w):
        s.c.drawCircle(x + d / 2, y - 13 * CAP / 2, d / 2, paint(col)); put(s, r, x + d + 6, y, f, INK); x += k + g

def main(out=OUT, crop=CROP):
    s = new_screen(); x0, y0, x1, y1 = page_frame(s, 2, 'North America'); assert (x0, x1) == (L, R)
    title_line(s, 'United States'); put(s, f'{len(usa)} cities across all 4 regions', L, y0 + 42, font(14, 100, 600), SOFT)
    f = font(98, 100, 800); base = px(y0 + 60 + ink_bounds('2', f).height()); nw = put(s, '23', L, base, f, INK, hang=.8); x2 = L + nw + 12
    put(s, 'states', x2, base, size_to('states', R - x2, 112.5, 750), INK, hang=.4); put(s, 'of 50', x2, base - ink_bounds('23', f).height() + 27 * CAP + 1.2, font(27, 108, 700), INK, hang=.4)
    legend(s, base + 26); usmap(s); b = MY + 605 * K
    put(s, FIRST, L, b + 26, font(14, 100, 600), SOFT); ratio('text', INK, CREAM); ratio('quiet text', SOFT, CREAM)
    ut, us = STATE_VISITS['UT'], VISITS['USA']
    entry_stamp(s, 107, 608.5, 'Salt Lake City', day_at(ut, ut['first_date'], 'Salt Lake City'), 'red', tilt=4, w=126)
    entry_stamp(s, 101, 663.5, 'Milwaukee', day_at(us, us['first_date'], 'Milwaukee'), 'green', tilt=-4, w=112)
    entry_stamp(s, 207, 640, 'Madison', day_at(us, us['first_date'], 'Madison'), 'blue', 'ring', 9)
    city_sticker(s, 'chicago', 311, 634, 102, 6)
    print('base', base, 'map bottom', b); finish(s, out)
    im = Image.open(out).convert('RGB'); im.crop(tuple(round(v * 3) for v in (30, MY - 6, 376, b + 6))).save(crop)

def px(v): return round(v * 3) / 3
if __name__ == '__main__': main(*sys.argv[1:])
