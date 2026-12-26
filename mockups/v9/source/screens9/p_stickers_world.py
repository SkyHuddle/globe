"""The Overview's world as vinyl: every visited country a small die-cut piece in its continent's colour (the US states page's own recipe, one size down), the rest of the land in the paper's tan.
Same projection, place and size as q_passport_common.world(). Neighbours in Western Europe are one piece of vinyl with the borders printed on it: cut apart, their white edges would fill the countries."""
from p_stickers_common import *
import p3_states as Z
from scipy import ndimage as nd
Q = 10                                                         # px a point, for cleaning shapes
LAND, SEAM = 0xFFD8CDB4, CREAM
VINK, THICK = 0xFF1C1B3A, 0xFFBCB6AF
ONE = (('PRT', 'ESP', 'FRA', 'NLD', 'DEU', 'ITA'),)            # cut as one
OUTW, INKW, SEAMW = 1.15, .75, .45
def paths(s_paths): p = skia.Path(); [p.addPath(q) for q in s_paths]; return p
def raster(p, W, H, ox, oy, stroke=0.):
    m = np.zeros((H, W), np.uint8); c = skia.Surface.MakeRasterDirect(skia.ImageInfo.MakeA8(W, H), m, W).getCanvas(); c.scale(Q, Q); c.translate(-ox, -oy); c.drawPath(p, skia.Paint(AntiAlias=False))
    if stroke: c.drawPath(p, skia.Paint(AntiAlias=False, Style=skia.Paint.kStroke_Style, StrokeWidth=stroke, StrokeJoin=skia.Paint.kRound_Join))
    return m > 0
dt = nd.distance_transform_edt
def windowed(fn):
    """Work on the shape's own window: the page is mostly empty."""
    def g(m, *a):
        ys, xs = np.nonzero(m)
        if not len(ys): return m
        P = 5 * Q; w = slice(max(ys.min() - P, 0), ys.max() + P), slice(max(xs.min() - P, 0), xs.max() + P); o = np.zeros_like(m); o[w] = fn(m[w], *a); return o
    return g
@windowed
def clean(m, close, open_, least):
    m = _shrink(_grow(m, close), close); m = _grow(_shrink(m, open_), open_) | (m & (nd.gaussian_filter(m.astype(np.float32), .5 * Q) > .62)); l, n = nd.label(m); a = nd.sum(m, l, range(1, n + 1)) / Q ** 2; return np.isin(l, 1 + np.flatnonzero(np.asarray(a) >= least)) if n else m
_grow = lambda m, r: dt(~m) <= r * Q
_shrink = lambda m, r: dt(m) > r * Q
grow, shrink = windowed(_grow), windowed(_shrink)
holes = windowed(lambda m: nd.binary_fill_holes(m))
def outline(m, ox, oy, sig):
    ys, xs = np.nonzero(m); P = 4 * Q; y_, x_ = max(ys.min() - P, 0), max(xs.min() - P, 0); m = m[y_:ys.max() + P, x_:xs.max() + P]; ox, oy = ox + x_ / Q, oy + y_ / Q
    f = nd.gaussian_filter(np.where(m, dt(m) - .5, .5 - dt(~m)).astype(np.float32), sig * Q) + 1e-5; f = np.pad(f, 1, constant_values=-9); p = skia.Path()
    for r in Z.contours(f): p.addPoly([skia.Point(float(x / Q + ox - 1 / Q), float(y / Q + oy - 1 / Q)) for x, y in r], True)
    p.setFillType(skia.PathFillType.kEvenOdd); return p
def vinyl(c, edge, ink, sheen=1.):
    """p6_03_united_states.vinyl at about two thirds: shadow, the side of the sheet, white vinyl, the printed ink. The caller prints the colour and then the light."""
    for dy, bl, al in ((1.7, 1.7, .26), (.9, .6, .46)): c.save(); c.translate(.25, dy); c.drawPath(edge, paint(0xFF33211A, al, blur=bl)); c.restore()
    c.save(); c.translate(.12, .5); c.drawPath(edge, paint(THICK)); c.restore(); c.drawPath(edge, paint(0xFF5E4F2C, .34, stroke=.45)); c.drawPath(edge, paint(WHITE)); c.drawPath(ink, paint(VINK))
def light(c, edge, b, sheen=1.):
    w, h = b.width(), b.height(); t = min(w, h); lean = .55; c.save(); c.clipPath(edge, True); x = b.left() + .26 * w
    for u, v, al in ((0, .26, .25), (.36, .44, .18)):
        p = skia.Path(); u, v = u * t, v * t; p.addPoly([skia.Point(x + q + s_ * lean * h / 2, b.centerY() - s_ * h / 2) for q, s_ in ((u, 1), (v, 1), (v, -1), (u, -1))], True); c.drawPath(p, paint(WHITE, al * sheen))
    c.restore()
def world_vinyl(s, x0, x1, y0, visited, top=83.7, foot=-55.5):
    W0 = 2 * flat(np.array([180.]), np.array([0.]))[0][0]; k = (x1 - x0) / W0; yt = flat(np.array([0.]), np.array([top]))[1][0]; yf = flat(np.array([0.]), np.array([foot]))[1][0]; cx = (x0 + x1) / 2; c = s.c
    def path(R_):
        p = skia.Path(); p.setFillType(skia.PathFillType.kEvenOdd)
        for r in R_: x, y = flat(r[:, 0], r[:, 1]); p.addPoly([skia.Point(float(cx + a * k), float(y0 + (yt - b) * k)) for a, b in zip(x, y)], True)
        return p
    L_ = [(iso if iso in visited else None, path(R_)) for iso, R_ in world_rings()]; clip = skia.Rect.MakeLTRB(PX0 + 14, y0 - 6, PX0 + PW - 3, y0 + 192)
    # the land nobody has been to yet: one calm shape, borders as thin as a printed map's
    ox, oy, W, H = int(PX0), int(y0 - 8), int(PW * Q), int(205 * Q); land = np.zeros((H, W), bool)
    for iso, p in L_:
        if not iso: land |= raster(p, W, H, ox, oy, .12)
    land = outline(clean(land, .35, .3, .8), ox, oy, .32); c.save(); c.clipRect(clip); c.drawPath(land, paint(LAND)); c.save(); c.clipPath(land, True)
    for iso, p in L_:
        if not iso: c.drawPath(p, paint(SEAM, stroke=.5))
    c.restore()
    # the pieces, northern ones first, so each lies over the one above it as the states do
    by = {}
    for iso, p in L_:
        if iso: by.setdefault(iso, []).append(p)
    groups = [tuple(g) for g in ONE]; groups = [tuple(i for i in g if i in by) for g in groups]; used = {i for g in groups for i in g}; groups += [(i,) for i in by if i not in used and i != 'BHS']; groups = [g for g in groups if g]
    done = []
    for g in groups:
        ms = {i: raster(paths(by[i]), W, H, ox, oy) for i in g}; u = np.zeros((H, W), bool)
        for m_ in ms.values(): u |= m_
        size = u.sum() / Q ** 2; big = size > 250; small = size < 12
        u = clean(u, 1.5 if g[0] in ('CAN', 'MEX') else 1.0 if big else .9 if len(g) > 1 else .7, .55 if big else .4, 14 if big else 5 if len(g) > 1 else 3 if not small else .4)
        l, n = nd.label(~u); a_ = nd.sum(~u, l, range(1, n + 1)) / Q ** 2; u = u | np.isin(l, 1 + np.flatnonzero(np.asarray(a_) < 24))      # pinholes of water: filled
        thin = u & ~grow(shrink(u, 1.25), 1.3)                    # Florida, Baja, Italy's boot: given enough width to carry colour between two ink lines
        if g[0] in ('USA', 'PRT'): u = u | grow(thin & u, .45)
        if small: u = grow(u, .75)                                # Costa Rica, Iceland's skerries: a touch fuller, or the ink eats them
        elif not big: u = grow(u, .35)
        knife = shrink(grow(u, OUTW + (2.2 if big else 1.6)), 2.2 if big else 1.6); knife = holes(knife) if not big else knife
        done.append((g, ms, u, knife, big, np.nonzero(u.any(1))[0].mean()))
    for g, ms, u, knife, big, _ in sorted(done, key=lambda d: (not d[4], d[5])):
        edge = outline(knife, ox, oy, .45); ink = outline(u, ox, oy, .5 if big else .38); body = outline(shrink(u, INKW if big else INKW * .8), ox, oy, .45 if big else .3); vinyl(c, edge, ink); c.drawPath(body, paint(COL[CONT[g[0]]]))
        if len(g) > 1:                                            # borders printed on the one piece
            D_ = np.stack([dt(~ms[i]) for i in g]); who = D_.argmin(0); c.save(); c.clipPath(outline(shrink(u, INKW * .4), ox, oy, .3), True)      # one line where two of them meet, whatever thin land lies between
            for j in range(len(g)): c.drawPath(outline((who == j) & grow(u, .6), ox, oy, .3), paint(VINK, stroke=SEAMW))
            c.restore()
        light(c, edge, edge.getBounds(), 1. if big else .8)
    c.restore(); s.changed()
    if 'BHS' in visited:
        x, y = flat(np.array([-76.6]), np.array([24.6])); a, b = cx + x[0] * k, y0 + (yt - y[0]) * k; o = lambda r: (lambda p: (p.addCircle(a, b, r), p)[1])(skia.Path()); vinyl(c, o(3.9), o(2.9)); c.drawPath(o(2.2), paint(COL['NA'])); s.changed()
    return y0 + (yt - yf) * k
def overview():
    import q_passport_2 as O
    keep = O.world; O.world = world_vinyl
    try: return O.overview()
    finally: O.world = keep
if __name__ == '__main__': save(overview(), 'after-passport-02-overview.png')
