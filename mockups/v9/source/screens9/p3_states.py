"""The states block of the Passport page, redrawn: every state readable on the map itself, no second row of small states.
python3 /home/user/v2/screens9/p3_states.py [outdir]
Shapes: us-atlas states-albers-10m (US Census, 2017). All borders are smoothed together, so neighbours still share one line."""
import sys, os; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9']
import functools, numpy as np, skia
from scipy import ndimage as ndi
from PIL import Image
import stickers
from kit import *
import p2_passport_page as Q
import p1_03_states_map as S
from p2_passport_page import P, FILL, RCOL, FIRST, B, STATES, font, ink_bounds, put, size_to, px, ratio, CAP, INK, GROUND, WHITE, M, BX, BW, LEFT, RIGHT

OUT = '/home/user/v2/out/v9/v3/passport3'
K = 356 / 960; MX, TOP = 18.5, 144                         # map scale; where the atlas origin sits in the block
H = 418                                                  # block height
LINE, CODE_Q = 0xFF7F7D88, 0xFF9C9AA4                    # empty outline, code of a state not visited
IN, OUTW = .45, 1.25                                     # the fill stops .45 inside the border, the white runs 1.25 outside: a 1.7 edge everywhere
q_, W_, H_ = 8, 372, 246                                 # raster the shapes are cleaned on: px a point, pt

# ---------- shapes ----------
def disk(r): n = int(np.ceil(r)); y, x = np.mgrid[-n:n + 1, -n:n + 1]; return x * x + y * y <= r * r
def grow(m, r): return ndi.distance_transform_edt(~m) <= r
def shrink(m, r): return ndi.distance_transform_edt(m) > r
def mask(rs):
    m = np.zeros((H_ * q_, W_ * q_), np.uint8); c = skia.Surface.MakeRasterDirect(skia.ImageInfo.MakeA8(m.shape[1], m.shape[0]), m, m.shape[1]).getCanvas(); c.scale(q_, q_)
    c.drawPath(S.path_of(rs), skia.Paint(AntiAlias=False)); return m > 0

def contours(g):
    """Marching squares at 0, linear between samples; closed rings in px."""
    h, w = g.shape; on = g > 0; nxt = {}
    def pt(e):
        k, y, x = e
        if k == 0: a, b = g[y, x], g[y, x + 1]; return x + a / (a - b), y
        a, b = g[y, x], g[y + 1, x]; return x, y + a / (a - b)
    code = on[:-1, :-1] * 8 + on[:-1, 1:] * 4 + on[1:, 1:] * 2 + on[1:, :-1] * 1
    T_, R_, B_, L_ = 0, 1, 2, 3
    seg = {1: [(L_, B_)], 2: [(B_, R_)], 3: [(L_, R_)], 4: [(R_, T_)], 5: [(L_, T_), (R_, B_)], 6: [(B_, T_)], 7: [(L_, T_)], 8: [(T_, L_)], 9: [(T_, B_)],
           10: [(T_, R_), (B_, L_)], 11: [(T_, R_)], 12: [(R_, L_)], 13: [(R_, B_)], 14: [(B_, L_)]}
    ys, xs = np.nonzero((code > 0) & (code < 15))
    for y, x in zip(ys.tolist(), xs.tolist()):
        e = ((0, y, x), (1, y, x + 1), (0, y + 1, x), (1, y, x))
        for a, b in seg[int(code[y, x])]: nxt[e[a]] = e[b]
    out = []
    while nxt:
        a0, a = nxt.popitem(); ring = [a0]
        while a != a0: ring.append(a); a = nxt.pop(a)
        out.append(np.array([pt(e) for e in ring], float))
    return out

@functools.lru_cache(None)
def shapes(close=1.5, open_=.75, sig=.62, least=11):
    """{code: rings in pt}. Inlets narrower than 2 x close are filled, spits narrower than 2 x open_ go, then all borders are smoothed at once."""
    codes = [c for c in S.atlas()[0] if c != 'DC']; lab = np.zeros((H_ * q_, W_ * q_), np.uint8)
    for i, c in enumerate(codes):
        rs = S.rings(c, K, tol=.02, least=.3) + (S.rings('DC', K, tol=.02) if c == 'MD' else []); lab[mask(rs)] = i + 1
    land = lab > 0; near = ndi.distance_transform_edt(~land, return_distances=False, return_indices=True)
    full = shrink(grow(land, close * q_), close * q_) | land; ak = lab[near[0], near[1]] == codes.index('AK') + 1; full = grow(shrink(full, open_ * q_), open_ * q_) & full | (full & ak)
    n, _ = ndi.label(full); a = np.bincount(n.ravel()); hi = codes.index('HI') + 1; big = a >= least * q_ * q_
    big |= np.isin(np.arange(len(a)), np.unique(n[lab == hi])) & (a >= 2.0 * q_ * q_); big[0] = False; full = big[n]
    lab = np.where(full, lab[near[0], near[1]], 0)
    f1 = ndi.gaussian_filter((lab == 0).astype(np.float32), sig * q_); f2 = np.zeros_like(f1); who = np.zeros_like(lab); F = {}
    for i, c in enumerate(codes):
        y, x = ndi.find_objects((lab == i + 1).astype(np.int32))[0]; p = 4 * q_; sl = (slice(max(0, y.start - p), y.stop + p), slice(max(0, x.start - p), x.stop + p))
        f = ndi.gaussian_filter((lab[sl] == i + 1).astype(np.float32), sig * q_, mode='constant'); F[c] = (sl, f); a, b, w = f1[sl], f2[sl], who[sl]
        up = f > a; b[...] = np.where(up, a, np.maximum(b, f)); a[...] = np.where(up, f, a); w[up] = i + 1
    out = {}
    for i, c in enumerate(codes):
        sl, f = F[c]; g = np.where(who[sl] == i + 1, f - f2[sl], f - f1[sl]) + 1e-7; g = np.pad(g[::2, ::2], 1, constant_values=-1); o = np.array([sl[1].start, sl[0].start]) - 2
        rs = [r * 2 + o for r in contours(g)]; m = max(map(S.area, rs))
        out[c] = [r / q_ for r in rs if S.area(r) > (.25 if c == 'HI' else 8) * (q_ * q_ if c != 'HI' else m * .02) or S.area(r) == m]
    return out

# ---------- drawing ----------
def offset(rs, d):
    """Rings moved out by d pt (in when negative), on a distance field, holes dropped."""
    m = mask(rs); y, x = ndi.find_objects(m.astype(np.int32))[0]; n = 4 * q_; m = np.pad(m[y, x], n)
    f = ndi.gaussian_filter(np.where(m, ndi.distance_transform_edt(m) - .5, .5 - ndi.distance_transform_edt(~m)).astype(np.float32), 2) + d * q_ + 1e-5
    out = contours(f); sg = [np.sum(r[:, 0] * np.roll(r[:, 1], -1) - r[:, 1] * np.roll(r[:, 0], -1)) for r in out]; big = max(sg, key=abs)
    return [(r + (x.start - n + .5, y.start - n + .5)) / q_ for r, v in zip(out, sg) if v * big > 0 and abs(v) > 40]
def die_cut(s, edge, fill, col):
    c = s.c; c.save(); c.translate(0, 1.1); c.drawPath(edge, paint(0xFF000000, .62, blur=1.3)); c.restore(); c.drawPath(edge, paint(WHITE)); c.drawPath(fill, paint(col))

CW, CHH = 24, 15.5                                       # a code chip
# code: chip centre x, y in the block. The column stands in the Atlantic from Cape Cod's latitude down, in the order the lines leave the coast.
CHIPS = dict(VT=(309, 160), NH=(337, 160), **{c: (375.5, 211.5 + 18.5 * i) for i, c in enumerate(('MA', 'RI', 'CT', 'NJ', 'DE', 'MD'))})
ANCHOR = dict(DE=(316.6, 97.2), MD=(317.9, 104.6))         # side by side on one peninsula: Delaware's middle, Maryland's Eastern Shore, atlas pt
ELBOW = dict(MA=361, RI=360, CT=358.5, NJ=357, DE=355.5, MD=354)
S.code_font = lambda z, mar: font(z, 95 if mar >= .5 else 84 if mar >= .3 else 76, 780)

def chip(s, code, x, y):
    r = lambda g: rrect(x - CW / 2 - g, y - CHH / 2 - g, CW + 2 * g, CHH + 2 * g, 5 + g); v = code in STATES
    if v:
        die_cut(s, r(1.2), r(-.5), FILL[code])
    else: s.c.drawPath(r(-.5), paint(LINE, stroke=1.0))
    f = font(12.5, 92.5, 780 if v else 650); put(s, code, x, y + 12.5 * CAP / 2, f, INK if v else B['quiet'], 'c')

def states_block(s, y):
    c = s.c; c.drawPath(rrect(BX, y, BW, H, 28), paint(B['bg']))
    f = font(108, 100, 800); base = px(y + 22 + ink_bounds('2', f).height()); nw = put(s, '23', LEFT, base, f, B['num'], hang=.8)
    x2 = LEFT + nw + 13; put(s, 'states', x2, base, size_to('states', RIGHT - x2, 112.5, 750), B['word'], hang=.4)
    put(s, 'of 50', x2, base - ink_bounds('23', f).height() + 30 * CAP + 1.4, font(30, 108, 700), B['word'], hang=.4)
    Q.legend(s, base + 27)
    sh = {k: [r + (MX, y + TOP) for r in v] for k, v in shapes().items()}; path = {k: S.path_of(v) for k, v in sh.items()}
    # the bare board: one path, so a shared border is one line
    p = skia.Path()
    for k in path:
        if k not in STATES: p.addPath(path[k])
    l = paint(LINE, stroke=1.0); l.setStrokeJoin(skia.Paint.kRound_Join); c.drawPath(p, l)
    leaders(s, sh, y)
    # the stickers, south first, so each one's shadow falls on the neighbour below it
    mid = {k: np.concatenate(v).mean(0) for k, v in sh.items()}
    order = sorted(STATES, key=lambda k: (k in ('NJ', 'MA'), -mid[k][1])); at = lambda k, d: S.path_of([r + (MX, y + TOP) for r in offset(shapes()[k], d)]); fill = {k: at(k, -IN) for k in order}
    for k in order: die_cut(s, at(k, OUTW), fill[k], FILL[k])
    small = []
    for i, k in enumerate(order):
        if k in CHIPS: continue
        got = S.seat(fill[k], [fill[o] for o in order[i + 1:]], k, ((16, 3), (15, 2.4), (14, 1.8), (13, 1.3), (12, .9), (12, .4), (12, .2), (12, .02)))
        if not got: small.append(k); continue
        g, x, yy = got; put(s, k, x, yy + g.getSize() * CAP / 2, g, INK, 'c'); print(k, g.getSize(), end='  ')
    for k in path:
        if k in STATES or k in CHIPS: continue
        if k == 'HI': a = np.concatenate(sh[k]); put(s, k, a[:, 0].min() + 14, a[:, 1].max() - 1, font(12, 92.5, 600), CODE_Q, 'c'); continue
        got = S.seat(path[k], [fill[o] for o in order], k, ((12, 1.6), (12, .9), (12, .4), (12, .2), (12, .02)))
        if not got: small.append(k); continue
        g, x, yy = got; put(s, k, x, yy + 12 * CAP / 2, font(12, {'95': 90, '84': 82.5}.get(str(wd(g, k)), 75), 600), CODE_Q, 'c')
    print('\nno room:', small)
    for k, (x, cy) in CHIPS.items(): chip(s, k, x, y + cy)
    put(s, FIRST, LEFT, y + H - 20, font(14, 100, 600), B['quiet'])
    ratio('lock-up', WHITE, B['bg']); ratio('quiet text', B['quiet'], B['bg']); ratio('quiet code', CODE_Q, B['bg']); ratio('outline', LINE, B['bg'])
    for r, v in RCOL.items(): ratio('code on ' + r, INK, v); ratio(r + ' dot', v, B['bg'])
    return y + H

def inner(rs):
    p = S.path_of(rs); b = p.getBounds(); xs, ys = np.meshgrid(np.arange(b.left(), b.right(), .4), np.arange(b.top(), b.bottom(), .4)); m = np.array([[p.contains(float(a), float(d)) for a, d in zip(u, v)] for u, v in zip(xs, ys)])
    d = ndi.distance_transform_edt(np.pad(m, 1))[1:-1, 1:-1]; i = np.unravel_index(d.argmax(), d.shape); return float(xs[i]), float(ys[i])

def wd(g, k): return min((95, 84, 76), key=lambda w: abs(font(g.getSize(), w, 780).measureText(k) - g.measureText(k)))

def leaders(s, sh, y):
    """Hairlines, under the stickers: from a dot in an empty state, or from beneath a sticker's edge."""
    for k, (x, cy) in CHIPS.items():
        rs = sh[k]; cy += y; v = k in STATES
        a = (MX + ANCHOR[k][0], y + TOP + ANCHOR[k][1]) if k in ANCHOR else inner(rs)
        p = skia.Path(); p.moveTo(*a)
        if k in ('VT', 'NH'): p.lineTo(x + (6 if k == 'VT' else 4), cy + CHH / 2)
        else: p.lineTo(ELBOW[k], cy); p.lineTo(x - CW / 2, cy)
        q = paint(WHITE if v else CODE_Q, stroke=1.0 if v else .8); q.setStrokeJoin(skia.Paint.kRound_Join); s.c.drawPath(p, q)
        if not v: s.c.drawCircle(*a, 1.5, paint(B['quiet']))
        print(k, 'from %.0f %.0f' % (a[0], a[1] - y), end='  ')

# ---------- the page, scrolled to the block ----------
def main(out=OUT):
    os.makedirs(out, exist_ok=True); Q.states_block = states_block; s, y0, y1, end = Q.page(2040); off = y0 - 106.33
    Q.view(s, off, out + '/01-states.png'); im = Image.open(out + '/01-states.png').convert('RGB'); t = 106.33 + TOP
    im.crop((24, round((t - 6) * 3), 1182, round((106.33 + H - 42) * 3))).save(out + '/01-states-map-crop.png'); print('block height', y1 - y0)
    print('contrast:', ', '.join(dict.fromkeys(P.RATIO)))
if __name__ == '__main__': main(*sys.argv[1:])
