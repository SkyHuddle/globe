"""Passport, scrolled to the collection. The place is a sticker, the visit is ink.
python3 /home/user/v2/screens9/p1_02_collection.py [out.png]
Every country sticker is made by rule from four facts: outline, name, continent, UN country number. See country_sticker()."""
import sys, os, math, functools; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9']
import numpy as np
import stickers
from kit import *
from kit import nav3
from kit.nav4 import add_button4
import v3_02_passport_refined as P
from v3_02_passport_refined import font, ink_bounds, put, NAMES, CONT, CAP, INK, GROUND, WHITE, M, skia, date
from passport.data import VISITS, STATE_VISITS
from passport import util as U
from scenes.world_data import cities

FIELD = dict(P.COL, OC=0xFFFF7AB8)
# second printing: the pale tint of the land; and the ink the visits are stamped in, a deep shade of the same hue
LAND = dict(NA=0xFFFFE3DC, SA=0xFFD9FBE4, EU=0xFFFFF3CF, AF=0xFFFFE9CF, AS=0xFFE9E4FF, OC=0xFFFFE3F0)
WATER = dict(NA=0xFFFF8475, SA=0xFF5ADE95, EU=0xFFFFD36B, AF=0xFFFFB063, AS=0xFFAFA3FF, OC=0xFFFF95C6)
STAMP = dict(NA=0xFF5E0718, SA=0xFF053D27, EU=0xFF5A2600, AF=0xFF571B00, AS=0xFF24106B, OC=0xFF5C0A35)
EDGE = 3.0
MON = 'JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC'.split()

# ---------- silhouettes: path centred on 0, the box for the land, and where the name goes ----------
def _arch(w, h):
    r = w / 2; p = skia.Path(); p.moveTo(-r, h / 2 - 9); p.lineTo(-r, -h / 2 + r)
    p.arcTo(skia.Rect.MakeXYWH(-r, -h / 2, w, w), 180, 180, False); p.lineTo(r, h / 2 - 9)
    p.quadTo(r, h / 2, r - 9, h / 2); p.lineTo(-r + 9, h / 2); p.quadTo(-r, h / 2, -r, h / 2 - 9); p.close(); return p
def _ticket(w, h, n=10):
    a, b = w / 2, h / 2; p = skia.Path(); p.moveTo(-a + n, -b); p.lineTo(a - n, -b)
    R = lambda x, y: skia.Rect.MakeLTRB(x - n, y - n, x + n, y + n)
    p.arcTo(R(a, -b), 180, -90, False); p.lineTo(a, b - n); p.arcTo(R(a, b), 270, -90, False)
    p.lineTo(-a + n, b); p.arcTo(R(-a, b), 0, -90, False); p.lineTo(-a, -b + n); p.arcTo(R(-a, -b), 90, -90, False); p.close(); return p
def _shield(w, h):
    a, b = w / 2, h / 2; r = 13; p = skia.Path(); p.moveTo(-a + r, -b); p.lineTo(a - r, -b); p.quadTo(a, -b, a, -b + r); p.lineTo(a, b * .12)
    p.cubicTo(a, b * .66, a * .42, b * .84, 4, b - 1.5); p.quadTo(0, b, -4, b - 1.5); p.cubicTo(-a * .42, b * .84, -a, b * .66, -a, b * .12)
    p.lineTo(-a, -b + r); p.quadTo(-a, -b, -a + r, -b); p.close(); return p
def _seal(r, n=14, d=3.4):
    t = np.linspace(0, 2 * math.pi, 721)[:-1]; q = r - d + d * np.abs(np.cos(n * t / 2)) ** .75 * 1.0
    p = skia.Path(); p.addPoly([skia.Point(float(a * math.sin(b)), float(-a * math.cos(b))) for a, b in zip(q, t)], True); return p
def _circle(r): p = skia.Path(); p.addCircle(0, 0, r); return p

# name -> outer path, land box (l, t, r, b), name (baseline of the last line, most width), name above or below the land
SHAPES = dict(
    square=(lambda: rrect(-55, -58, 110, 116, 21), (-44, -48, 44, 13), 35, 90),
    circle=(lambda: _circle(60), (-42, -52, 42, 8), 28, 94),
    arch=(lambda: _arch(108, 122), (-42, -54, 42, 12), 35, 88),
    ticket=(lambda: _ticket(118, 112), (-48, -46, 48, 8), 26, 100),
    shield=(lambda: _shield(112, 124), (-42, -29, 42, 40), -33, 92),
    seal=(lambda: _seal(62), (-42, -52, 42, 8), 28, 94))
WIDE, TALL, EVEN = ('ticket', 'square', 'seal'), ('arch', 'circle', 'shield', 'square'), ('circle', 'seal', 'ticket', 'square', 'arch', 'shield')

SALT = 761          # spreads neighbouring numbers over the family
def shape_of(iso, size):
    """Fixed for ever: the family that suits the land's proportions, then the UN country number picks one in it."""
    a = size[0] / size[1]; fam = WIDE if a > 1.3 else TALL if a < .8 else EVEN
    return fam[int(U.ISO[iso]) * SALT % 1009 % len(fam)]

def outline(iso):
    """Main land and near islands. A country that is an archipelago (no island holds half of it) keeps all its islands."""
    polys = U.world()[U.ISO[iso]]; ar = [U._area(p[0]) for p in polys]
    if max(ar) < .5 * sum(ar): return U._norm([p[0] for p, a in zip(polys, ar) if a > .004 * max(ar)], [])
    rings = U.land(polys, []); tot = sum(map(U._area, rings)); side = lambda L: max(np.ptp(np.concatenate(L), 0))
    for x in sorted(rings, key=U._area)[:-1]:                       # a speck so far out that it shrinks the country is left off
        rest = [y for y in rings if y is not x]
        if U._area(x) < .006 * tot and side(rest) < .95 * side(rings): rings = rest
    return U._norm(rings, [])

def land_path(rings, q, ox, oy, tol=1.5, r=1.6):
    """The coast at sticker size: vertices closer than tol dropped, specks dropped, corners rounded by r, as a cutter would."""
    out = skia.Path(); big = max(np.ptp(R_, 0).max() for R_ in rings) * q
    for R_ in rings:
        w = np.ptp(R_, 0).max() * q
        if w < 2.6 and big > 20: continue
        a = R_ * q + (ox, oy); a = U.simplify(a, tol if w > 9 else .9); p = skia.Path(); p.addPoly([skia.Point(*map(float, v)) for v in a[:-1]], True); e = skia.Path()
        skia.Paint(Style=skia.Paint.kFill_Style, PathEffect=skia.CornerPathEffect.Make(r)).getFillPath(p, e); out.addPath(e)
    return out

def fit_name(nm, w, big=27):
    """One line as wide as it can be; two lines when one would fall under 17 pt."""
    f = U.fit_font(nm, w, big, wght=800, hi=120, lo=80)
    if f.getSize() >= 17 or ' ' not in nm: return [(nm, f)]
    k = min(U.fit_font(t, w, 18.5, wght=800, hi=120, lo=85).getSize() for t in nm.split(' ', 1))
    return [(t, U.fit_font(t, w, k, wght=800, hi=120, lo=85)) for t in nm.split(' ', 1)]

def marks_of(iso):
    v = VISITS[iso]; L = [v['first_date']] + [r['date'] for r in v['returns']]; more = 0
    if iso == 'USA':          # home: the dates on record, then how many other years hold a trip
        L.append(STATE_VISITS['UT']['first_date']); ys = set(y for c in cities() if c['country'] == 'USA' for y in c['years'])
        more = len(ys - {int(d[:4]) for d in L})
    return L, more

def mask(fn, k=2, n=160):
    s = skia.Surface(n * k, n * k); c = s.getCanvas(); c.clear(0); c.scale(k, k); c.translate(n / 2, n / 2); fn(c)
    return s.makeImageSnapshot().toarray()[..., 3] > 100

def country_sticker(s, cx, cy, iso, tilt=None, k=1.0):
    c, cont, r = s.c, CONT[iso], U.rng('sticker ' + iso); shp = outline(iso); kind = shape_of(iso, shp[2]); mk, box, base, nw = SHAPES[kind]
    out = mk(); rot = float(r.uniform(2, 5) * r.choice([-1, 1])) if tilt is None else tilt; F, W = FIELD[cont], WATER[cont]
    names = fit_name(NAMES[iso], nw); lead = names[0][1].getSize() * CAP + 4.5; n = len(names)
    y = base + ((n - 1) * lead - (6 if n > 1 else 0) if kind == 'shield' else 0)
    rows = [(nm, f, y - (n - 1 - i) * lead) for i, (nm, f) in enumerate(names)]
    (l, t, rr, b) = box
    if kind == 'shield': t = y + 6
    else: b = rows[0][2] - names[0][1].getSize() * CAP - 5
    keep = skia.Op(out, stroke_of(out, 2 * (EDGE + 3)), skia.kDifference_PathOp); best = None
    for d in (0, 7, 14, 21, 28):                                   # the land steps aside until the first postmark has clear water
        for L_, R_ in ((l + d, rr), (l, rr - d)):
            q, ox, oy = P.fit_map(shp, (L_, t, R_, b), keep); path = land_path(shp[0], q, ox, oy); m = plan_marks(iso, out, path, rows, first=True)
            if best is None or m < best[0] - .02: best = (m, path)
        if best[0] < .3: break
    path = best[1]
    c.save(); c.translate(cx, cy); c.rotate(rot); c.scale(k, k); shadow(s, out, dy=2.5, blur=3.2, alpha=.6)
    c.drawPath(out, paint(WHITE)); field = skia.Op(out, stroke_of(out, 2 * EDGE), skia.kDifference_PathOp)
    c.save(); c.clipPath(field, True); c.drawPaint(paint(F)); water_lines(c, path, W)
    a = r.uniform(0, 2 * math.pi); dx, dy = 1.1 * math.cos(a), 1.1 * math.sin(a); small, large = skia.Path(), skia.Path()
    for one in contours(path): (small if thin(one) else large).addPath(one)
    pale = paint(LAND[cont], stroke=1.6); pale.setStyle(skia.Paint.kStrokeAndFill_Style)
    c.drawPath(small, paint(INK, stroke=3.8)); c.drawPath(small, pale)   # little islands are fattened so they survive the size
    c.save(); c.translate(dx, dy); c.drawPath(large, paint(LAND[cont])); c.restore(); c.drawPath(large, paint(INK, stroke=1.5)); c.restore()
    for nm, f, yy in rows: put(s, nm, 0, yy, f, INK, 'c')
    P.ratio(f'name on {cont}', INK, F); P.ratio(f'name on {cont} water', INK, W); P.ratio(f'ink on {cont}', STAMP[cont], F)
    draw_marks(c, plan_marks(iso, out, path, rows), out, STAMP[cont], F, r); c.restore()
    print(iso, kind, 'tilt %.1f' % rot, 'names', [round(f.getSize(), 1) for _, f, _ in rows], 'ring cost %.2f' % best[0])

def thin(p):
    """An island too small or too slim for its fill to show inside the line."""
    a = np.array([(p.getPoint(i).x(), p.getPoint(i).y()) for i in range(p.countPoints())]); x, y = a[:, 0], a[:, 1]; m = max(np.ptp(a, 0))
    return m < 8.5 or (m < 20 and abs(np.dot(x, np.roll(y, 1)) - np.dot(y, np.roll(x, 1))) / 2 / m < 3)

def contours(path):
    L, cur = [], None
    for verb, pts in path:
        if verb == skia.Path.kMove_Verb: cur = skia.Path(); cur.moveTo(pts[0]); L.append(cur)
        elif verb == skia.Path.kLine_Verb: cur.lineTo(pts[1])
        elif verb == skia.Path.kQuad_Verb: cur.quadTo(pts[1], pts[2])
        elif verb == skia.Path.kCubic_Verb: cur.cubicTo(pts[1], pts[2], pts[3])
        elif verb == skia.Path.kClose_Verb: cur.close()
    return L

def water_lines(c, land, col, k=6, n=136):
    """The coast echoed out to sea, as chart engravers draw water: bands at true distance from the land, wider as they go."""
    S = skia.Surface(n * k, n * k); q = S.getCanvas(); q.clear(0); q.scale(k, k); q.translate(n / 2, n / 2); q.drawPath(land, paint(INK))
    d = U.ndi.distance_transform_edt(S.makeImageSnapshot().toarray()[..., 3] < 128) / k; d = U.ndi.gaussian_filter(d, .5 * k); a = np.zeros_like(d)
    for u, v in ((0, 4.2), (8.8, 14), (20, 26), (32.5, 39), (45.5, 52), (58.5, 65), (71.5, 78), (84.5, 91)): a = np.maximum(a, np.clip((d - u) * k + .5, 0, 1) * np.clip((v - d) * k + .5, 0, 1))
    im = np.zeros(d.shape + (4,), np.uint8); im[..., 0], im[..., 1], im[..., 2] = (col >> 16) & 255, (col >> 8) & 255, col & 255; im[..., 3] = (a * 255).astype(np.uint8)
    c.drawImageRect(skia.Image.fromarray(im, colorType=skia.kRGBA_8888_ColorType), skia.Rect.MakeXYWH(-n / 2, -n / 2, n, n), skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint())

def stroke_of(path, w):
    p = skia.Paint(Style=skia.Paint.kStroke_Style, StrokeWidth=w); q = skia.Path(); p.getFillPath(path, q); return q

# ---------- the visits ----------
MF = lambda: font(11.5, 85, 800)
def mark(c, kind, text_, ink, field):
    """ring: the first visit, an open postmark. bar / block: a return, solid ink with the words left open. Drawn round 0."""
    f = MF(); w, h = mark_box(kind, text_); mid = lambda t_, y, col: c.drawString(t_, -(ink_bounds(t_, f).left() + ink_bounds(t_, f).right()) / 2, y, f, paint(col))
    if kind == 'ring': c.drawCircle(0, 0, w / 2 - 1, paint(ink, stroke=1.9))
    else: c.drawPath(rrect(-w / 2, -h / 2, w, h, 3.5), paint(ink))
    col = ink if kind == 'ring' else field
    if kind == 'bar': mid(' '.join(text_), 11.5 * CAP / 2, col)
    else: mid(text_[0], -1.5, col); mid(text_[1], 9.9, col)
def mark_text_box(kind, text_):
    f = MF(); return (ink_bounds(' '.join(text_), f).width(), 9) if kind == 'bar' else (max(ink_bounds(v, f).width() for v in text_), 20)
def mark_box(kind, text_):
    w, h = mark_text_box(kind, text_); return (39, 39) if kind == 'ring' else (w + 11, 18) if kind == 'bar' else (w + 9, 30)

def plan_marks(iso, out, land, rows, first=False):
    """Each mark looks for the place on the sticker's rim where it covers least land and no name; its words stay on the sticker."""
    dates, more = marks_of(iso); L = [('first' if i == 0 else 'back', (MON[int(d[5:7]) - 1], d[:4])) for i, d in enumerate(dates)]
    if first: L, more = L[:1], 0
    if more: L.append(('more', (f'+{more}',)))
    k, n = 2, 160; full = mask(lambda q: q.drawPath(out, paint(INK))); ld = mask(lambda q: (q.drawPath(land, paint(INK)), q.drawPath(land, paint(INK, stroke=2))))
    def nm(q):
        for t_, f, y in rows: w = ink_bounds(t_, f).width(); q.drawRect(skia.Rect.MakeLTRB(-w / 2 - 2.5, y - f.getSize() * CAP - 2.5, w / 2 + 2.5, y + 4), paint(INK))
    name = mask(nm); used = np.zeros_like(full); I = lambda m: np.pad(m.astype(np.int32).cumsum(0).cumsum(1), ((1, 0), (1, 0)))
    plan = []
    for role, tx in L:
        best = None; Fu, La, Na, Us = map(I, (full, ld, name, used))
        def cnt(A, x, y, w, h):
            x0, x1, y0, y1 = (int(np.clip(round((v + n / 2) * k), 0, n * k)) for v in (x - w / 2, x + w / 2, y - h / 2, y + h / 2))
            return (A[y1, x1] - A[y0, x1] - A[y1, x0] + A[y0, x0]) / max(1, (x1 - x0) * (y1 - y0))
        for kind in dict(first=('ring',), back=('bar', 'block'), more=('bar',))[role]:
            tw, th = mark_text_box(kind, tx); bw, bh = mark_box(kind, tx)
            for x in np.arange(-60, 60.1, 1.5):
                for y in np.arange(-60, 60.1, 1.5):
                    if cnt(Fu, x, y, tw + (8 if kind != "ring" else 4), th + 5) < .999: continue
                    ins = cnt(Fu, x, y, bw, bh)
                    cost = 9 * cnt(Na, x, y, bw, bh) + 2.4 * cnt(La, x, y, bw, bh) + 3 * cnt(La, x, y, tw, th) + 12 * cnt(Us, x, y, bw + 4, bh + 4) + (.9 if ins > .985 else 0) + 1.2 * (1 - ins) - .12 * y / 60 + (.1 if kind == 'block' else 0)
                    if best is None or cost < best[0]: best = (cost, x, y, kind)
        if best is None: print('no room', iso, tx); continue
        cost, x, y, kind = best; bw, bh = mark_box(kind, tx); plan.append((kind, tx, x, y))
        if first: return cost
        x0, x1, y0, y1 = (int(np.clip((v + n / 2) * k, 0, n * k)) for v in (x - bw / 2, x + bw / 2, y - bh / 2, y + bh / 2)); used[y0:y1, x0:x1] = True
    return plan

def draw_marks(c, plan, out, ink, field, r):
    c.save(); c.clipPath(out, True)
    for kind, tx, x, y in plan:
        a = float(r.uniform(4, 9) * r.choice([-1, 1])) if kind == 'ring' else float(r.uniform(-4, 4))
        c.save(); c.translate(x, y); c.rotate(a); mark(c, kind, tx, ink, field); c.restore()
    c.restore()

# ---------- the screen ----------
X = (69, 201, 333)
# newest visit first, home ahead of all; a city sticker hangs under its own country. x is a column, y the centre
SHEET = [('USA', 0, 211), ('PER', 1, 209), ('MAR', 2, 212), ('GBR', 0, 345), ('BRA', 1, 344), ('MEX', 2, 346), ('ISL', 0, 479), ('PRT', 1, 480), ('BHS', 2, 480),
         ('CRI', 0, 613), ('lisbon', 1, 588), ('JPN', 2, 614), ('GRC', 0, 748), ('DEU', 1, 697), ('kyoto', 2, 720),
         ('COL', 1, 832), ('NLD', 2, 830)]

def main(out='/home/user/v2/out/v9/v3/passport/02-collection.png', sheet=''):
    s = Screen(bg=GROUND)
    if sheet:                                                       # proof sheet of all 19 countries
        for i, iso in enumerate(P.ORDER[:18] if sheet == '1' else P.ORDER[18:]): country_sticker(s, X[i % 3], 74 + 140 * (i // 3), iso)
        print(s.save(out)); return
    P.us_states(s, 104 - (8 * 24 + 7 * 2.667 + 28), 24)
    put(s, 'Collection', M, 135, font(25, 112.5, 700), WHITE, hang=.5)
    for i, col, y in SHEET:
        if i.islower(): stickers.draw(s.c, i, X[col] + (5 if col == 1 else -4), y, 74, tilt_deg=6 if col == 1 else -5)
        else: country_sticker(s, X[col], y, i)
    P.edge_fade(s, 768, 832); nav3.tab_bar3(s, 2); add_button4(s)
    n = 24; sh = skia.GradientShader.MakeLinear([skia.Point(0, 62.6), skia.Point(0, 68.5)], [T.rgba(GROUND, 1 * (1 - (lambda t: t * t * (3 - 2 * t))(i / n))) for i in range(n + 1)])
    s.c.drawRect(skia.Rect.MakeLTRB(0, 0, 402, 68.5), skia.Paint(Shader=sh, Dither=True)); s.changed()
    status_bar(s); home_indicator(s)
    print('contrast:', ', '.join(dict.fromkeys(P.RATIO))); print(s.save(out))

if __name__ == '__main__': main(*sys.argv[1:])
