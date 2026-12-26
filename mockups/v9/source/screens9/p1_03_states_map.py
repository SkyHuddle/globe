"""Passport, detailed pass, 03: the road-trip sticker map. An alternative to the grid of state tiles.
python3 /home/user/v2/screens9/p1_03_states_map.py [out.png] [board=dark|coral]
Shapes: node_modules/us-atlas/states-albers-10m.json, US Census Bureau state boundaries (2017) in an Albers equal-area projection with
Alaska and Hawaii as insets. Closed polygons, real borders."""
import sys, os; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9']
import collections, functools
import numpy as np, skia
from scipy import ndimage as ndi
from kit import *
from kit import nav, nav3
from kit.nav4 import add_button4
from passport.util import rng
from passport.states import FIPS
from passport.data import STATES
from scenes.globe2 import _topo, _polys
import r2_03_passport as R2
import v3_02_passport_refined as P
from v3_02_passport_refined import font, ink_bounds, put, size_to, px, ratio, CAP, INK, GROUND, WHITE, M, BX, BW, LEFT, RIGHT

CORAL, SUN, GREEN, VIOLET, PINK = 0xFFFF6A5A, 0xFFFFC53D, 0xFF34D17F, 0xFF9B8CFF, 0xFFFF7AB8
# five colours, no two neighbours alike
FILL = dict(WA=GREEN, OR=VIOLET, CA=SUN, NV=CORAL, UT=GREEN, AZ=VIOLET, CO=PINK, TX=CORAL, LA=SUN, MN=SUN, WI=VIOLET, IL=CORAL,
            MO=GREEN, MI=GREEN, IN=SUN, OH=PINK, TN=PINK, GA=VIOLET, FL=GREEN, PA=SUN, NY=CORAL, NJ=GREEN, MA=VIOLET)
assert set(FILL) == set(STATES) and len(FILL) == 23
LAST = 'Latest: Missouri, June 2024'                      # the newest first visit in the sample dates (screens/s08_states.py)
SMALL = ['VT', 'NH', 'MA', 'RI', 'CT', 'NJ', 'DE', 'MD']  # drawn again, larger, north to south
EDGE, GROW = 1.7, .45                                     # the white die-cut edge, pt; the fill swells this much, which closes lagoons and slivers
BOARD = dict(dark=dict(bg=0xFF19181C, num=CORAL, word=WHITE, quiet=0xFFB9B7BF, line=0xFF77757F, shadow=.60),
             coral=dict(bg=CORAL, num=INK, word=INK, quiet=INK, line=0xFF7A231B, shadow=.34))
CODE = {v: k for k, v in FIPS.items()}


# ---------- shapes ----------
def simplify(p, tol):
    """Douglas-Peucker on an open line."""
    keep = np.zeros(len(p), bool); keep[[0, -1]] = True; todo = [(0, len(p) - 1)]
    while todo:
        a, b = todo.pop()
        if b - a < 2: continue
        d = p[b] - p[a]; n = np.hypot(*d); q = p[a + 1:b] - p[a]
        e = np.abs(q[:, 0] * d[1] - q[:, 1] * d[0]) / n if n > 1e-9 else np.hypot(q[:, 0], q[:, 1])
        i = int(e.argmax())
        if e[i] > tol: keep[a + 1 + i] = True; todo += [(a, a + 1 + i), (a + 1 + i, b)]
    return p[keep]

@functools.lru_cache(None)
def atlas():
    d, arcs = _topo('us-atlas/states-albers-10m.json')
    return {CODE[g['id']]: _polys(g) for g in d['objects']['states']['geometries'] if g.get('id') in CODE}, arcs

def area(r): return abs(np.sum(r[:, 0] * np.roll(r[:, 1], -1) - r[:, 1] * np.roll(r[:, 0], -1))) / 2

def rings(code, k, tol=.32, least=2.2):
    """Outer rings of a state at k points a unit; islands under `least` square points go."""
    P_, arcs = atlas(); out = []
    for poly in P_[code]:
        r = np.concatenate([arcs[i] if i >= 0 else arcs[~i][::-1] for i in poly[0]]) * k
        out.append(r)
    big = max(map(area, out))
    return [closed(r, tol) for r in out if area(r) >= least or area(r) == big]

def closed(r, tol):
    j = int(np.hypot(*(r - r[0]).T).argmax()); return np.concatenate([simplify(r[:j + 1], tol)[:-1], simplify(r[j:], tol)[:-1]])

def path_of(rs, dx=0, dy=0):
    p = skia.Path()
    for r in rs: p.addPoly([skia.Point(float(x + dx), float(y + dy)) for x, y in r], True)
    return p


# ---------- the stickers ----------
def code_font(z, mar): return font(z, 95 if mar >= .5 else 84, 780)      # a narrower cut where it is tight

def seat(p, over, code, sizes):
    """Where the code sits: the largest (size, margin) that fits wholly in what the stickers on top leave showing, most central first."""
    b = p.getBounds(); q = 6; m = np.zeros((int((b.height() + 2) * q), int((b.width() + 2) * q)), np.uint8); x0, y0 = b.left() - 1, b.top() - 1
    c = skia.Surface.MakeRasterDirect(skia.ImageInfo.MakeA8(m.shape[1], m.shape[0]), m, m.shape[1]).getCanvas(); c.scale(q, q); c.translate(-x0, -y0)
    c.drawPath(p, skia.Paint(AntiAlias=False)); whole = m > 0
    e = skia.Paint(AntiAlias=False, BlendMode=skia.BlendMode.kClear, Style=skia.Paint.kStrokeAndFill_Style, StrokeWidth=2 * (EDGE + GROW))
    for o in over: c.drawPath(o, e)
    on = m > 0; dist = ndi.distance_transform_edt(np.pad(on, 1))[1:-1, 1:-1]; cy, cx = ndi.center_of_mass(on)
    for z, mar in sizes:
        k = ink_bounds(code, code_font(z, mar)); bw, bh = int((k.width() + 2 * mar) * q) | 1, int((z * CAP + 2 * mar) * q) | 1
        ok = ndi.minimum_filter(on.astype(np.uint8), size=(bh, bw), mode='constant') > 0
        if ok.any():
            room = ndi.distance_transform_edt(np.pad(ok, 1))[1:-1, 1:-1]; yy, xx = np.nonzero(ok)      # room to spare round the box, then the middle
            i = (np.minimum(room[yy, xx], 5 * q) - .30 * np.hypot(yy - cy, xx - cx)).argmax()
            return code_font(z, mar), x0 + (xx[i] + .5) / q, y0 + (yy[i] + .5) / q
    return None

def lay(rs, code, move=True):
    """The shape as it was stuck down: turned by up to 2 degrees and nudged by up to a point, the same way every time."""
    r = rng('road' + code); a = np.concatenate(rs); cx, cy = (a.min(0) + a.max(0)) / 2; span = max(a.max(0) - a.min(0))
    rot = float(r.uniform(.8, 2.0) * r.choice([-1, 1]) * (min(1, 52 / span) if move else 1.5)); dx, dy = r.uniform(-.9, .9, 2) if move else (0, 0)
    m = skia.Matrix(); m.setRotate(rot, float(cx), float(cy)); m.postTranslate(float(dx), float(dy)); p = path_of(rs); p.transform(m); return p, rot

def swell(p, g=GROW):
    """The shape grown by g with its holes dropped: lagoons behind barrier islands close up instead of leaving white crumbs."""
    q = skia.Paint(Style=skia.Paint.kStrokeAndFill_Style, StrokeWidth=2 * g, StrokeJoin=skia.Paint.kRound_Join); d = skia.Path(); q.getFillPath(p, d, None, 12)
    d = skia.Simplify(d) or d; pm = skia.PathMeasure(d, True); cs = []
    while True:
        n = pm.getLength()
        if n > 0:
            v = np.array([[z.x(), z.y()] for z in (pm.getPosTan(u)[0] for u in np.arange(0, n, .12))])
            if len(v) > 2: cs.append((np.sum(v[:, 0] * np.roll(v[:, 1], -1) - v[:, 1] * np.roll(v[:, 0], -1)) / 2, v))
        if not pm.nextContour(): break
    big = max(cs, key=lambda z: abs(z[0]))[0]; return path_of([v for a, v in cs if a * big > 0])

def stick(s, p, col, B, edge=EDGE, tag=''):
    p = swell(p, .8 if 'TX' in tag else GROW); c = s.c; e = paint(WHITE, stroke=2 * edge); e.setStyle(skia.Paint.kStrokeAndFill_Style); e.setStrokeJoin(skia.Paint.kRound_Join)
    sh = paint(0xFF000000, B['shadow'], blur=1.5); sh.setStyle(skia.Paint.kStrokeAndFill_Style); sh.setStrokeWidth(2 * edge); sh.setStrokeJoin(skia.Paint.kRound_Join)
    c.save(); c.translate(0, 1.3); c.drawPath(p, sh); c.restore()
    c.drawPath(p, e); c.drawPath(p, paint(col))


# ---------- the block ----------
def outline(s, k, x, y, B):
    """The bare board: every border that touches a state not visited, each drawn once."""
    P_, arcs = atlas(); who = collections.defaultdict(set)
    for code, polys in P_.items():
        for poly in polys:
            r = np.concatenate([arcs[i] if i >= 0 else arcs[~i][::-1] for i in poly[0]]) * k
            if area(r) < (9 if code == 'AK' else 3) and len(polys) > 1: continue
            for i in (i for ring in poly for i in ring): who[i if i >= 0 else ~i].add(code)
    p = skia.Path()
    for i, w in who.items():
        if w <= set(STATES) or w == {'DC', 'MD'}: continue
        q = simplify(arcs[i] * k, .6); p.addPoly([skia.Point(float(a + x), float(b + y)) for a, b in q], len(q) > 3 and np.allclose(q[0], q[-1]))
    q = paint(B['line'], stroke=1.0); q.setStrokeJoin(skia.Paint.kRound_Join); s.c.drawPath(p, q)

def states_block(s, y, B):
    c = s.c; k = 366 / 960; mx, top = 18 - 0 * k, y + 116; H = 460
    c.drawPath(rrect(BX, y, BW, H, 28), paint(B['bg']))
    # the lock-up, the width of the block, as "19 countries" is on the poster above it
    f = font(108, 100, 800); base = px(y + 20 + ink_bounds('2', f).height()); nw = put(s, '23', LEFT, base, f, B['num'], hang=.8)
    x2 = LEFT + nw + 13; f3 = size_to('states', RIGHT - x2, 112.5, 750); put(s, 'states', x2, base, f3, B['word'], hang=.4)
    f4 = font(30, 108, 700); put(s, 'of 50', x2, base - ink_bounds('23', f).height() + 30 * CAP + 1.4, f4, B['word'], hang=.4)
    print(f'numeral base {base:.1f}, states {f3.getSize():.1f} pt')
    outline(s, k, mx, top, B)
    order = sorted(STATES, key=lambda q: (q == 'NY', -max(map(area, rings(q, k)))) if q not in ('NJ', 'MA') else (2, 0))        # small ones go on last, so nothing covers them
    laid = [(q, *lay([r + (mx, top) for r in rings(q, k, tol=.5, least=12)], q)) for q in order]
    for code, p, _ in laid: stick(s, p, FILL[code], B, tag=code)
    for i, (code, p, rot) in enumerate(laid):
        at = seat(p, [o[1] for o in laid[i + 1:]], code, ((16, 3), (15, 2.4), (14, 1.8), (13, 1.3), (12, .9), (12, .4 + 1e-6), (12, .2)))
        if not at: print(code, 'no code', end='  '); continue
        f, x, yy = at; z = f.getSize(); c.save(); c.translate(x, yy); c.rotate(rot); put(s, code, 0, z * CAP / 2, f, INK, 'c'); c.restore(); print(code, z, end='  ')
    print()
    # the small states again, at one larger scale, so none is lost
    ry = y + 376; step = (RIGHT - LEFT) / len(SMALL); kk = k * 1.3
    for i, code in enumerate(SMALL):
        rs = rings(code, 1); a = np.concatenate(rs); w, h = a.max(0) - a.min(0); q = min(kk * (1.9 if code in ('RI', 'DE') else 1.3 if code in ('CT', 'NJ') else 1), 40 / w)
        rs = rings(code, q, tol=dict(RI=1.0, MD=1.5).get(code, .5), least=60); a = np.concatenate(rs); cx = LEFT + step * (i + .5)
        rs = [r - (a.min(0) + a.max(0)) / 2 + (cx, ry) for r in rs]
        if code in STATES: stick(s, lay(rs, code, False)[0], FILL[code], B)
        else: l = paint(B['line'], stroke=1.0); l.setStrokeJoin(skia.Paint.kRound_Join); c.drawPath(path_of(rs), l)
        put(s, code, cx, ry + 34, font(13, 95, 780 if code in STATES else 600), B['word'] if code in STATES else B['quiet'], 'c')
    put(s, LAST, LEFT, y + H - 18, font(14, 100, 600), B['quiet'])
    ratio('numeral', B['num'], B['bg']); ratio('lock-up words', B['word'], B['bg']); ratio('quiet text', B['quiet'], B['bg']); ratio('quiet outline', B['line'], B['bg'])
    ratio('white edge on board', WHITE, B['bg'])
    for q, n in ((CORAL, 'coral'), (SUN, 'sun'), (GREEN, 'green'), (VIOLET, 'violet'), (PINK, 'pink')): ratio('code on ' + n, INK, q)
    return y + H


def top_fade(s):
    """Scroll edge under the clock: what has scrolled up sinks into the ground."""
    n = 20; cols = [T.rgba(GROUND, 1.0 * (1 - (lambda t: t * t * (3 - 2 * t))(i / n))) for i in range(n + 1)]
    sh = skia.GradientShader.MakeLinear([skia.Point(0, 55.6), skia.Point(0, 60)], cols)
    s.c.drawRect(skia.Rect.MakeLTRB(0, 0, 402, 62), skia.Paint(Shader=sh, Dither=True)); s.changed()


def main(out='/home/user/v2/out/v9/v3/passport/03-states-sticker-map.png', board='dark'):
    s = Screen(bg=GROUND); B = BOARD[board]; seam = 104 + 1 / 6                                      # the poster stays on whole pixels
    bottom = R2.TOP + R2.PT + 19 * R2.ROW + R2.PB; s.c.save(); s.c.translate(0, seam - bottom); R2.countries(s); s.c.restore()
    P.RATIO.clear(); y1 = states_block(s, 112, B); lab = y1 + 31
    put(s, 'Stamps', M, lab, font(25, 112.5, 700), WHITE, hang=.5); m = lab + 63
    for iso, cx, dy, q, r in (('ISL', 78, 113, .86, 3), ('MEX', 216, 111, .86, -4), ('JPN', 338, 117, .86, 5),
                              ('PER', 58, 0, .76, -3), ('MAR', 175, 0, .84, 4), ('GBR', 317, -1, .92, -4)): P.stamp(s, cx, m + dy, iso, q, r)
    P.edge_fade(s, 768, 832); top_fade(s); nav3.tab_bar3(s, 2); add_button4(s); status_bar(s); home_indicator(s)
    nav.report(); print('block ends', y1); print('contrast:', ', '.join(dict.fromkeys(P.RATIO))); print(s.save(out))


if __name__ == '__main__':
    a = sys.argv[1:]; main(*[v for v in a if '=' not in v], **dict(v.split('=', 1) for v in a if '=' in v))
