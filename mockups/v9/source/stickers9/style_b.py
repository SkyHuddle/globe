"""Style B, "Real vinyl": die-cut vinyl stickers that follow the subject's own silhouette.

draw(canvas, country, cx, cy, size): size is the cut sticker's width in pt; canvas is 1 unit = 1 pt.
The artwork is vector (skia paths, one ink weight). The vinyl (cut line, edge, laminate, shadow, curl)
is computed from the artwork's own alpha at twice the device resolution.
"""
import math, os, functools
import numpy as np
import skia
from scipy import ndimage as ndi

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, '..', 'fonts', 'ofl_archivo_Archivo[wdth,wght].ttf')
OUT = '/home/user/v2/out/v9/v3/stickers2'
GROUND = (0xF6, 0xF1, 0xE7)

INK = 0x1C1B3A
CREAM = 0xFFF3DB
RED, RED_D = 0xEB4531, 0xC42D2B
YEL, YEL_D = 0xFFC233, 0xF59A23
PINK, PINK_D = 0xFF9FB4, 0xF26D8D
BLUE, BLUE_D = 0x3D7BE0, 0x2A57B8
TEAL, TEAL_D = 0x1FA597, 0x137A78
SNOW_D = 0xBFD8F2
W = 2.3          # the one ink weight


# ------------------------------------------------------------------ paths
def spline(pts, closed=True, t=0.5):
    """Catmull-Rom through pts; a point given as (x, y, 1) is a hard corner."""
    n = len(pts)
    P = [np.array(p[:2], float) for p in pts]
    C = [len(p) > 2 for p in pts]

    def tan(i):
        if C[i]:
            return np.zeros(2)
        if not closed and i in (0, n - 1):
            return np.zeros(2)
        return (P[(i + 1) % n] - P[(i - 1) % n]) * t
    path = skia.Path()
    path.moveTo(*P[0])
    for i in range(n if closed else n - 1):
        j = (i + 1) % n
        a, b = P[i] + tan(i) * 2 / 3, P[j] - tan(j) * 2 / 3
        path.cubicTo(*a, *b, *P[j])
    if closed:
        path.close()
    return path


def poly(*pts):
    p = skia.Path()
    p.addPoly([skia.Point(*q) for q in pts], True)
    return p


def circ(x, y, r):
    p = skia.Path()
    p.addCircle(x, y, r)
    return p


def rrect(x, y, w, h, r):
    p = skia.Path()
    p.addRoundRect(skia.Rect.MakeXYWH(x, y, w, h), r, r)
    return p


def union(*ps):
    out = ps[0]
    for p in ps[1:]:
        out = skia.Op(out, p, skia.PathOp.kUnion_PathOp)
    return out


def tr(path, dx=0, dy=0, rot=0, s=1, sx=None):
    m = skia.Matrix()
    m.setScale(s if sx is None else sx, s)
    m.postRotate(rot)
    m.postTranslate(dx, dy)
    q = skia.Path(path)
    q.transform(m)
    return q


def rgb(c, a=1.0):
    return skia.Color((c >> 16) & 255, (c >> 8) & 255, c & 255, int(a * 255))


def fill(c, path, col):
    c.drawPath(path, skia.Paint(AntiAlias=True, Color=rgb(col)))


def line(c, path, col=INK, w=W):
    c.drawPath(path, skia.Paint(AntiAlias=True, Color=rgb(col), Style=skia.Paint.kStroke_Style, StrokeWidth=w,
                                StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join))


def shape(c, path, col, *inside, w=W):
    """Fill, then flat tones clipped inside, then the ink line. inside: (path, colour)."""
    fill(c, path, col)
    c.save()
    c.clipPath(path, skia.ClipOp.kIntersect, True)
    for item in inside:
        if len(item) == 2:
            fill(c, *item)
        else:
            line(c, item[0], item[1], item[2])
    c.restore()
    line(c, path, w=w)


# ------------------------------------------------------------------ lettering
@functools.lru_cache(None)
def glyphs(text, wdth):
    from fontTools.ttLib import TTFont
    from fontTools.varLib import instancer
    from fontTools.pens.recordingPen import DecomposingRecordingPen
    f = instancer.instantiateVariableFont(TTFont(FONT), {'wght': 900, 'wdth': wdth})
    gs, cmap = f.getGlyphSet(), f.getBestCmap()
    out = []
    for ch in text:
        pen = DecomposingRecordingPen(gs)
        gs[cmap[ord(ch)]].draw(pen)
        contours, cur = [], []
        for op, a in pen.value:
            if op == 'moveTo':
                cur = [np.array(a[0], float)]
            elif op == 'lineTo':
                s, e = cur[-1], np.array(a[0], float)
                cur += [s + (e - s) * u for u in np.linspace(0, 1, 25)[1:]]
            elif op == 'qCurveTo':
                pts = [np.array(q, float) for q in a]
                for k in range(len(pts) - 1):
                    s, q = cur[-1], pts[k]
                    e = pts[k + 1] if k == len(pts) - 2 else (pts[k] + pts[k + 1]) / 2
                    cur += [(1 - u) ** 2 * s + 2 * u * (1 - u) * q + u * u * e for u in np.linspace(0, 1, 13)[1:]]
            elif op == 'closePath':
                s, e = cur[-1], cur[0]
                cur += [s + (e - s) * u for u in np.linspace(0, 1, 25)[1:-1]]
                contours.append(np.array(cur))
        out.append(contours)
    return out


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


def outline(sd, k, ox, oy):
    """Zero line of a signed distance field sampled at k px a unit -> skia path."""
    p = skia.Path()
    for r in contours(np.pad(sd + 1e-5, 1, constant_values=-9.)):
        p.addPoly([skia.Point(float((x - .5) / k + ox), float((y - .5) / k + oy)) for x, y in r], True)
    p.setFillType(skia.PathFillType.kEvenOdd)
    return p


PLATE_CLOSE = 7.0        # notches beside a letter (over the foot of an L, under the arm of a Y) become fillets of this radius


def _plate(word, x0, x1, top, bot, plate, drop, ends=(4, 4)):
    """The ink under a name. The letters and a foot that runs the whole width, thickened together: the lower lip follows bot(u) as one line, not a bump per letter."""
    k, pad = 10, 14
    us = np.linspace(0, 1, 60)
    T_, B_ = np.array([float(top(u)) for u in us]), np.array([float(bot(u)) for u in us])
    X = x0 + (x1 - x0) * us
    ox, oy = x0 - pad, float(T_.min()) - pad
    w, h = int((x1 - x0 + 2 * pad) * k), int((B_.max() - oy + pad + drop) * k)
    m = np.zeros((h, w), np.uint8)
    c = skia.Surface.MakeRasterDirect(skia.ImageInfo.MakeA8(w, h), m, w).getCanvas()
    c.scale(k, k); c.translate(-ox, -oy)
    solid = skia.Paint(AntiAlias=False)
    c.drawPath(word, solid)
    ring = lambda a, b, y0, y1: poly(*[(float(p), float(q)) for p, q in zip(X[a:b], y0[a:b])], *[(float(p), float(q)) for p, q in zip(X[a:b][::-1], y1[a:b][::-1])])
    c.drawPath(ring(5, 55, T_ + 4.0, B_), solid)                        # solid between the letters
    q = np.linspace(x0 + ends[0], x1 - ends[1], 60)                     # the foot; it stops short of the ends, so a round C or J keeps its round corner
    c.drawPath(poly(*[(float(a), float(np.interp(a, X, B_ - .16 * (B_ - T_)))) for a in q], *[(float(a), float(np.interp(a, X, B_)) + .75) for a in q[::-1]]), solid)
    on = m > 0
    for d in range(1, int(drop * k) + 1):                               # the depth of the letters
        if d % 3 == 0 or d == int(drop * k):
            on[d:] |= m[:-d] > 0
    r = plate - .75
    d = ndi.distance_transform_edt(~on)
    big = ndi.distance_transform_edt(ndi.binary_fill_holes(d < (r + PLATE_CLOSE) * k)) - PLATE_CLOSE * k
    return outline(ndi.gaussian_filter(big.astype(np.float32), .28 * k), k, ox, oy)


def lettering(c, text, x0, x1, top, bot, col, col_d, wdth=100, gap=2.6, plate=3.1, drop=2.6, split=0.56):
    """Chunky word filling x0..x1 between the curves top(u) and bot(u), on a merged ink plate."""
    G = glyphs(text, wdth)
    ws, hs = [], max(k[:, 1].max() for g in G for k in g)
    for g in G:
        ws.append((min(k[:, 0].min() for k in g), max(k[:, 0].max() for k in g)))
    tot = sum(b - a for a, b in ws)
    k = (x1 - x0 - gap * (len(G) - 1)) / tot
    word, x = skia.Path(), x0
    word.setFillType(skia.PathFillType.kWinding)
    for g, (a, b) in zip(G, ws):
        lo = min(q[:, 1].min() for q in g)
        hi = max(q[:, 1].max() for q in g)
        for q in g:
            X = x + (q[:, 0] - a) * k
            v = (q[:, 1] - lo) / (hi - lo)
            u = (X - x0) / (x1 - x0)
            Y = bot(u) + (top(u) - bot(u)) * v
            word.addPoly([skia.Point(float(i), float(j)) for i, j in zip(X, Y)], True)
        x += (b - a) * k + gap
    # fatten a hair so every corner of the letter is a radius, not a point
    pen = skia.Paint(Style=skia.Paint.kStroke_Style, StrokeWidth=1.5, StrokeJoin=skia.Paint.kRound_Join)
    fat = skia.Path()
    pen.getFillPath(word, fat, None, 16)
    word = union(skia.Simplify(word), skia.Simplify(fat))
    # the plate: ink that hugs the letters, solid in between, on one even lower lip
    fill(c, _plate(word, x0, x1, top, bot, plate, drop, [.45 * k * (b - a) if ch in rnd_ else 4 for ch, (a, b), rnd_ in ((text[0], ws[0], 'CGJOSU'), (text[-1], ws[-1], 'CDGOSU'))]), INK)
    fill(c, word, col)
    c.save()
    c.clipPath(word, skia.ClipOp.kIntersect, True)
    us = np.linspace(-0.05, 1.05, 40)
    lower = [(x0 + (x1 - x0) * u, top(u) + (bot(u) - top(u)) * split) for u in us]
    fill(c, poly(*[(float(a), float(b)) for a, b in lower], (x1 + 9, 200), (x0 - 9, 200)), col_d)
    c.restore()
    return word


# ------------------------------------------------------------------ JAPAN
def blossom(c, x, y, r, rot=0):
    pet = spline([(0, 0.1, 1), (-0.30, -0.30), (-0.50, -0.68), (-0.33, -0.98), (0, -1.03), (0.33, -0.98),
                  (0.50, -0.68), (0.30, -0.30)])
    flower = union(*[tr(pet, x, y, rot + 72 * i, r) for i in range(5)], circ(x, y, r * .4))
    def ray(a, r0, r1):
        a = math.radians(a)
        return spline([(x + math.sin(a) * r * r0, y - math.cos(a) * r * r0),
                       (x + math.sin(a) * r * r1, y - math.cos(a) * r * r1)], False)
    shape(c, flower, PINK, (circ(x, y, r * .40), PINK_D),
          *[(ray(rot + 72 * i, .84, 1.1), PINK_D, 1.5) for i in range(5)])
    for i in range(5):
        line(c, ray(rot + 72 * i + 36, .56, .74), INK, 1.5)
        line(c, ray(rot + 72 * i, 0, .38), 0xFFFFFF, 1.1)
        a = math.radians(rot + 72 * i)
        fill(c, circ(x + math.sin(a) * r * .50, y - math.cos(a) * r * .50, r * .085), YEL)


def bud(c, x, y, r, rot):
    b = spline([(0, 0.9, 1), (-0.95, 0.1), (-0.45, -1.0), (0.1, -1.25, 1), (0.6, -0.9), (0.95, 0.1)])
    cup = spline([(-1.3, 0.25, 1), (0, 0.55), (1.3, 0.25, 1), (0.6, 1.5), (-0.6, 1.5)])
    b = tr(b, x, y, rot, r)
    shape(c, b, PINK, (tr(cup, x, y, rot, r), 0x8A4B43))


def _curve(*p): return spline(list(p), False, .28)
def _minus(a, b): return skia.Op(a, b, skia.PathOp.kDifference_PathOp)
def _both(a, b): return skia.Op(a, b, skia.PathOp.kIntersect_PathOp)
def _arch(u): return np.sin(np.pi * np.clip(u, 0, 1))


def japan(c):
    """Second pass (v9): the pagoda stands on garden pines, higher, and nothing of it touches the name."""
    sun = circ(69, 31, 28); shape(c, sun, RED, (_minus(sun, circ(62, 25, 29)), RED_D))
    fuji = spline([(43, 34, 1), (47, 32.5), (51, 34.5), (55, 32), (60, 34.5, 1), (70, 54), (85, 77), (110, 101, 1), (110, 116, 1), (0, 116, 1), (0, 100, 1), (22, 77), (35, 54)])
    fuji = _both(fuji, poly((10.5, 0), (104, 0), (104, 103), (10.5, 103)))
    shade = spline([(56, 30, 1), (54, 46), (62, 62), (59, 80), (70, 120, 1), (130, 120, 1), (100, 70, 1), (64, 30, 1)])
    snow = spline([(36, 28, 1), (66, 28, 1), (84, 72, 1), (77, 65), (73, 60, 1), (70, 68), (66.5, 71), (63, 60, 1), (59.5, 65), (55.5, 77), (51.5, 65), (48, 59, 1), (45, 65), (41.5, 69), (38.5, 61, 1), (33, 65), (24, 74, 1)])
    shape(c, fuji, BLUE, (shade, BLUE_D), (snow, 0xFFFFFF), (_both(snow, shade), SNOW_D), (snow, INK, W * .85))
    px = 91; c.save(); c.translate(0, -17)
    def roof(y, w, h): return spline([(px - w, y + .5, 1), (px - w * .55, y - h * .38), (px - w * .3, y - h, 1), (px + w * .3, y - h, 1), (px + w * .55, y - h * .38), (px + w, y + .5, 1), (px + w * .8, y + 3.4, 1), (px - w * .8, y + 3.4, 1)])
    line(c, spline([(px, 50), (px, 38)], False), INK, 3.2)
    T = ((93, 19, 8.5, 10.5), (76, 15.5, 8, 8), (60.5, 12, 9, 6.2))
    for y, w, h, bw in T:
        body = poly((px - bw, y), (px + bw, y), (px + bw, y + 14), (px - bw, y + 14))
        shape(c, body, CREAM, (poly((px + bw * .3, y), (px + bw, y), (px + bw, y + 14), (px + bw * .3, y + 14)), YEL), (spline([(px - bw * .3, y), (px - bw * .3, y + 14)], False), INK, 1.4), (spline([(px + bw * .3, y), (px + bw * .3, y + 14)], False), INK, 1.4))
    for y, w, h, bw in T: shape(c, roof(y, w, h), RED, (poly((px + 2, y - 12), (px + 30, y - 12), (px + 30, y + 6), (px + 5, y + 6)), RED_D))
    c.restore()
    # clipped garden pines, one mass, under the lowest storey
    pads = union(circ(76, 93.5, 7), circ(86, 90.6, 7.4), circ(97, 91, 7.4), circ(105, 95.5, 6.2), rrect(69, 93, 42, 14, 5))
    shape(c, pads, TEAL, (tr(pads, 2.5, 7.4), TEAL_D), (_curve((82, 86.6), (85.4, 85.7), (88.4, 86.8)), 0x8FE0C2, 1.6), (_curve((73.4, 89.8), (75.6, 89), (77.6, 89.4)), 0x8FE0C2, 1.6))
    br = [spline([(9.6, 98), (10.4, 81), (17, 65), (24, 46), (30, 33), (29, 24)], False), spline([(12, 73), (22, 69), (32, 71), (37, 67)], False), spline([(23, 50), (14, 42), (10, 34)], False)]
    for b, w in zip(br, (3.4, 2.6, 2.6)): line(c, b, INK, w + W)
    for b, w in zip(br, (3.4, 2.6, 2.6)): line(c, b, 0x8A4B43, w - .9)
    bud(c, 28.8, 21, 4.0, -8); bud(c, 38.6, 64.4, 3.9, 42); blossom(c, 11, 77, 12.2, -14); blossom(c, 24.5, 51, 10.6, 22); blossom(c, 9.5, 34, 8.6, 5)
    lettering(c, 'JAPAN', 3, 107, lambda u: 100 - 3.5 * _arch(u), lambda u: 123 + 5.5 * _arch(u), CREAM, PINK, wdth=100)


# ------------------------------------------------------------------ MEXICO
def mexico(c):
    # sun with cut rays
    sx, sy = 57, 36
    ray = [tr(spline([(-5.6, -20, 1), (-2.5, -27), (0, -35, 1), (2.5, -27), (5.6, -20, 1)]), sx, sy, a) for a in range(0, 360, 30)]
    burst = union(circ(sx, sy, 23), *ray)
    shape(c, burst, YEL_D)
    shape(c, circ(sx, sy, 20.5), YEL)
    # saguaro
    def cact(p, w):
        line(c, p, INK, w + 2 * W)
    trunk = spline([(17, 104), (17, 45)], False)
    arm1 = spline([(17, 78), (8, 77), (4.6, 71), (4.5, 60)], False)
    arm2 = spline([(17, 70), (25, 69), (28.6, 64), (28.5, 55)], False)
    # pyramid
    cxp, steps = 60, [(47, 92, 14), (38.5, 78, 14), (30, 64.5, 13.5), (21.5, 52, 12.5)]
    for hw, y, h in steps:
        s = poly((cxp - hw, y + h), (cxp - hw + 2.6, y), (cxp + hw - 2.6, y), (cxp + hw, y + h))
        shape(c, s, 0xF0713F, (poly((cxp + hw * .42, y - 2), (cxp + 60, y - 2), (cxp + 60, y + 20), (cxp + hw * .42, y + 20)), 0xCC4F33),
              (poly((0, y), (120, y), (120, y + 3.6), (0, y + 3.6)), 0xFF9A5C))
    temple = poly((cxp - 12.5, 52), (cxp - 12.5, 38), (cxp + 12.5, 38), (cxp + 12.5, 52))
    shape(c, temple, 0xF0713F, (poly((cxp + 5.5, 30), (cxp + 20, 30), (cxp + 20, 60), (cxp + 5.5, 60)), 0xCC4F33))
    shape(c, rrect(cxp - 15.5, 33.5, 31, 6.5, 1.2), CREAM)
    fill(c, rrect(cxp - 4, 43.5, 8, 9, 0.6), INK)
    stair = poly((cxp - 8, 52), (cxp + 8, 52), (cxp + 12.5, 108), (cxp - 12.5, 108))
    shape(c, stair, CREAM, *[(poly((30, y), (90, y), (90, y + 2.4), (30, y + 2.4)), INK) for y in np.arange(57.5, 108, 5.6).tolist()])
    # cactus in front
    for p, w in ((arm1, 8), (arm2, 8), (trunk, 12.5)):
        line(c, p, INK, w + W)
    for p, w in ((arm1, 8), (arm2, 8), (trunk, 12.5)):
        line(c, p, TEAL, w - W)
    c.save(); c.translate(2.6, 0)
    line(c, spline([(17, 104), (17, 45)], False), TEAL_D, 4.4)
    c.restore()
    for x, y0, y1 in ((14.6, 48, 55), (14.6, 60, 70), (14.6, 82, 90), (28.4, 57, 62), (4.5, 62, 68)):
        line(c, spline([(x, y0), (x, y1)], False), 0x8FE0C2, 1.5)
    for x, y in ((17, 38), (28.5, 50)):
        fl = union(*[circ(x + dx, y + dy, 2.7) for dx, dy in ((-2.8, .6), (0, -1.6), (2.8, .6))])
        shape(c, fl, PINK_D)
    # agave
    ax, ay = 96, 104
    for a, l, col in ((-78, 21, TEAL_D), (78, 19, TEAL_D), (-52, 29, TEAL), (54, 26, TEAL_D), (-26, 36, TEAL), (29, 34, TEAL_D), (2, 40, TEAL)):
        leaf = tr(spline([(-3.6, 0, 1), (-4.9, -l * .45), (0, -l, 1), (4.9, -l * .45), (3.6, 0, 1)]), ax, ay, a)
        half = tr(poly((0, 4), (0, -l), (9, -l), (9, 4)), ax, ay, a)
        shape(c, leaf, col, (half, TEAL_D))
    # papel picado, hung from the name
    cols = [PINK_D, YEL, TEAL, RED, YEL_D]
    cols = [RED, YEL, PINK_D, TEAL, YEL_D]
    fw = 18.6
    for i in range(5):
        x = 56 + (i - 2) * (fw + 1.3)
        u = (x - 4) / 104
        y = 118 - 4.5 * math.sin(math.pi * u) + 1
        rot = -(4.5 * math.pi / 104) * math.cos(math.pi * u) * 57.3
        h, k = 23, fw / 2
        edge = [(-k, 0), (k, 0), (k, h - 3.5)]
        n = 3
        f = skia.Path(); f.moveTo(-k, 0); f.lineTo(k, 0); f.lineTo(k, h - 3)
        for j in range(n):
            xa = k - fw * j / n
            f.arcTo(skia.Rect.MakeLTRB(xa - fw / n, h - 3 - fw / n / 2, xa, h - 3 + fw / n / 2), 0, 180, False)
        f.close()
        f = tr(f, x, y, rot)
        cut = [spline([(0, 10.6, 1), (-2, 13), (0, 15.4, 1), (2, 13)])]
        cut += [tr(spline([(0, -2.1, 1), (-1.7, -4.2), (0, -6.4, 1), (1.7, -4.2)]), 0, 13, a) for a in (90, 270)]
        cut += [circ(-5.6, 17.9, 1.15), circ(0, 18.4, 1.15), circ(5.6, 17.9, 1.15)]
        shape(c, f, cols[i], *[(tr(q, x, y, rot), CREAM) for q in cut])
    lettering(c, 'MEXICO', 1.5, 110.5, lambda u: 98 - 4.5 * np.sin(np.pi * np.clip(u, 0, 1)), lambda u: 119 - 4.5 * np.sin(np.pi * np.clip(u, 0, 1)),
              YEL, YEL_D, wdth=88, gap=2.4)


# ------------------------------------------------------------------ PERU
def peru(c):
    # the peak
    peak = spline([(20, 104, 1), (32, 70), (43, 46), (50, 23), (57.5, 8), (65, 5), (72, 13), (77, 30), (86, 46), (96, 62), (103, 80, 1), (103, 104, 1)])
    sh = spline([(66, 0, 1), (62, 16), (69, 30), (64, 44), (74, 60), (70, 76), (80, 110, 1), (130, 110, 1), (90, 0, 1)])
    shape(c, peak, TEAL, (sh, TEAL_D),
          (spline([(57, 18), (54, 30), (47, 44)], False), 0x8FE0C2, 1.7),
          (spline([(80, 52), (86, 66)], False), TEAL, 1.7), (spline([(73, 34), (76, 42)], False), TEAL, 1.7))
    # cloud across the shoulder
    cl = union(rrect(70, 45, 40, 9, 4.5), circ(83, 44, 6.6), circ(93, 41.5, 8), circ(102, 46, 5.6))
    shape(c, cl, 0xFFFFFF, (rrect(60, 49.6, 60, 9, 0), SNOW_D))
    # terraces: stepped hill, stone face under each green shelf
    G1, STONE, STONE_D = 0x9CCB57, 0xF1D09A, 0xD9A865
    for i, y in enumerate((62, 74, 86, 98)):
        l, r = 33 - i * 6.5, 95 + i * 3.6
        t = skia.Path()
        t.moveTo(l, 114); t.lineTo(l, y + 11); t.quadTo(l + .3, y + 7, l + 5, y + 5.6)
        t.quadTo(62, y - 4.5, r - 5, y + .4); t.quadTo(r, y + 1.4, r, y + 5.5); t.lineTo(r, 114); t.close()
        shape(c, t, G1, (tr(t, 0, 4.6), STONE), (tr(t, 0, 4.6), INK, 1.5))
        for q in range(2):
            x, yy = r - 5.5 - q * 9.5 - (i % 2) * 3, y + 9.6 - q * .6
            line(c, spline([(x, yy), (x - 4, yy - .2)], False), STONE_D, 1.6)
    # llama
    WOOL, WOOL_D = CREAM, 0xF0CFA0
    def leg(x, col, w=8):
        shape(c, poly((x, 78), (x + w, 78), (x + w - .8, 112), (x + .8, 112)), col)
    leg(43, WOOL_D); leg(69, WOOL_D)
    leg(34, WOOL); leg(77, WOOL)
    tail = union(circ(88, 60, 5), circ(91, 65, 4.6), circ(89.5, 70, 3.8))
    shape(c, tail, WOOL, (circ(93, 69, 6), WOOL_D))
    # body: fleece as merged scallops
    b = [(38, 62, 9), (32, 70, 8), (33, 77, 7.4), (42, 80, 8), (52, 81.5, 7.6), (62, 81.5, 7.6), (72, 80.5, 7.8), (81, 76, 7.6), (84, 68, 7.4),
         (80, 61, 7.6), (71, 58.5, 7.6), (61, 58.5, 7), (50, 60, 7), (31.5, 52, 6.6), (30.5, 61, 7), (38, 52, 7), (30.5, 43, 5.8), (37.5, 42, 6.6)]
    fleece = union(poly((32, 40), (38, 40), (42, 58), (80, 60), (84, 74), (74, 82), (36, 80)), *[circ(*q) for q in b])
    under = spline([(24, 82, 1), (36, 79), (50, 84), (66, 82), (80, 76), (84, 62), (95, 60, 1), (95, 100, 1), (24, 100, 1)])
    neck_sh = spline([(41, 30, 1), (39, 42), (41, 54), (48, 60, 1), (50, 40, 1)])
    shape(c, fleece, WOOL, (under, WOOL_D), (neck_sh, WOOL_D))
    for x, y, a in ((33, 58, 0), (39, 67, 0), (33, 48, 0), (80, 70, 0)):
        c.save(); c.translate(x, y)
        line(c, spline([(-2.4, -.6), (0, 1.3), (2.4, -.6)], False), INK, 1.4); c.restore()
    # blanket
    bl = spline([(47, 53.5, 1), (59, 50.5), (73, 52, 1), (75.5, 66), (75, 79, 1), (61, 81.5), (47.5, 80, 1), (46, 66)])
    def band(y, h):
        return spline([(40, y + 1, 1), (61, y + .5), (82, y - .5, 1), (82, y - .5 + h, 1), (61, y + .5 + h), (40, y + 1 + h, 1)])
    dia = [poly((x, 63 + d), (x + 3.3, 67 + d), (x, 71 + d), (x - 3.3, 67 + d)) for x, d in ((50.5, .2), (57.4, .1), (64.3, -.1), (71.2, -.4))]
    shape(c, bl, RED, (band(61, 12), INK), (band(62.4, 9.2), YEL), *[(d, RED_D) for d in dia], (band(56.5, 1.7), PINK), (band(76, 5.6), PINK_D))
    for x in (50, 55.5, 61, 66.5, 72):
        line(c, spline([(x, 81), (x, 84.6)], False), INK, 3.6)
        line(c, spline([(x, 81), (x, 84.4)], False), YEL, 1.5)
    # collar
    col = spline([(24.6, 49.4, 1), (34, 52.6), (44.6, 48, 1), (45, 52.5, 1), (34, 57.2), (24.6, 54, 1)])
    shape(c, col, RED)
    shape(c, circ(33, 59.4, 3), YEL)
    # head
    for ex, rot in ((38.5, 13), (29, -7)):
        ear = tr(spline([(-3.6, 2, 1), (-4, -6), (0.6, -14.5), (3.4, -6), (3.6, 2, 1)]), ex, 21, rot)
        shape(c, ear, WOOL, (tr(spline([(-1, 2, 1), (-1.4, -5), (0.4, -10), (1.5, -5), (1.4, 2, 1)]), ex, 21, rot), PINK_D))
    head = spline([(13.4, 34.5), (15.5, 30.4), (22, 28.2), (26, 22), (33, 19), (41, 22.5), (43.5, 31), (41, 39.5), (33, 43), (24, 42.6), (16, 41)])
    shape(c, head, WOOL, (spline([(12, 38, 1), (20, 40), (30, 41), (38, 37), (44, 28, 1), (50, 50, 1), (12, 50, 1)]), WOOL_D))
    tuft = union(circ(28.5, 21, 4.4), circ(34, 18.6, 5), circ(39.8, 21.4, 4.6))
    shape(c, tuft, WOOL)
    eye = spline([(27.2, 31.8), (29.4, 29), (32, 31.8), (29.6, 34.4)])
    fill(c, eye, INK); fill(c, circ(28.9, 30.7, .85), 0xFFFFFF)
    for dx, dy in ((2.6, -1.9), (3.1, 0.1)):
        line(c, spline([(31.0, 31.0 + dy * .35), (31.0 + dx, 31.0 + dy)], False), INK, 1.2)
    fill(c, spline([(13, 33.6), (15.2, 31), (18, 32), (16, 34.6)]), INK)
    line(c, spline([(15.6, 35), (17.4, 37.6), (21.6, 37.2)], False), INK, 1.5)
    fill(c, circ(34.5, 36.4, 2.3), PINK)
    lettering(c, 'PERU', 6, 108, lambda u: 106 - 4 * u, lambda u: 132 + 2.5 * np.sin(np.pi * np.clip(u, 0, 1)) - 4 * u,
              0xFF7A45, RED, wdth=100, gap=2.8)


ART = {'japan': (japan, -2.5), 'mexico': (mexico, 1.8), 'peru': (peru, -1.5)}
FOLD = {}                       # no decorative folds: a folded corner means "this sticker has a photo" (the photo code makes that one)


# ------------------------------------------------------------------ vinyl
def _art(country, k, S):
    """Art at k px per art unit, centred on (56, 68) in an S x S layer. Returns premultiplied float RGBA."""
    fn, rot = ART[country]
    surf = skia.Surface.MakeRaster(skia.ImageInfo.Make(S, S, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType))
    c = surf.getCanvas()
    c.clear(0)
    c.translate(S / 2, S / 2); c.scale(k, k); c.rotate(rot); c.translate(-56, -68)
    fn(c)
    return np.asarray(surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)).astype(np.float32) / 255


BORDER = 4.7
CLOSE, OPEN, FOOT, KEEP, SOFT = 20., 9., 70., 4.2, 1.5     # the knife's rulers, in art units


def _cut(alpha, k):
    """The cut line as a signed distance in px, positive inside. The knife follows a broad curve: inlets bridged at radius CLOSE (FOOT under the name),
    bumps rounded at OPEN, and white never thinner than KEEP round the ink. Worked out at 4 px a unit whatever the size drawn, so one sticker has one outline everywhere."""
    q = 4.
    f = q / k
    dt = ndi.distance_transform_edt
    a = (ndi.zoom(alpha, f, order=1, mode='nearest', grid_mode=True) if abs(f - 1) > 1e-6 else alpha) > .5
    pad = int(FOOT * q) + 8
    a = np.pad(a, pad)
    d = dt(~a)
    ruler = lambda r: dt(ndi.binary_fill_holes(d < (BORDER + r) * q)) > r * q
    s = ruler(CLOSE)
    ys = np.nonzero(a.any(1))[0]
    s |= ruler(FOOT) & (np.arange(a.shape[0]) > ys[-1] - 9 * q)[:, None]
    s = (dt(~(dt(s) > OPEN * q)) <= OPEN * q) | (d < KEEP * q)
    g = lambda m, w: ndi.gaussian_filter((dt(m) - dt(~m)).astype(np.float32), w * q)
    z = np.maximum(g(s, SOFT), BORDER * .74 * q - d.astype(np.float32))
    z = ndi.gaussian_filter(z, .5 * q)[pad:-pad, pad:-pad]
    if abs(f - 1) > 1e-6:
        z = ndi.zoom(z, (alpha.shape[0] / z.shape[0], alpha.shape[1] / z.shape[1]), order=1, mode='nearest', grid_mode=True)[:alpha.shape[0], :alpha.shape[1]]
    return z / q * k


@functools.lru_cache(None)
def _bounds(country):
    k, h = 4, 104
    s = _cut(_art(country, k, 2 * h * k)[..., 3], k) > 0
    ys, xs = np.where(s)
    return (xs.min() / k - h, (xs.max() + 1) / k - h, ys.min() / k - h, (ys.max() + 1) / k - h)


def _smooth(x, a, b):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def _shift(m, dx, dy):
    return ndi.shift(m, (dy, dx), order=1, mode='constant')


def render(country, px_per_pt, size):
    """The finished sticker with its shadow, as premultiplied RGBA, 2x supersampled."""
    x0, x1, y0, y1 = _bounds(country)
    f = size / (x1 - x0)                      # pt per art unit
    k = px_per_pt * 2 * f
    S = int(math.ceil(208 * k / 2)) * 2
    art = _art(country, k, S)
    sd = _cut(art[..., 3], k)
    mask = np.clip(sd + 0.5, 0, 1).astype(np.float32)
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
    X, Y = (xx - S / 2) / k, (yy - S / 2) / k   # art units from the centre

    # printed vinyl
    col = np.ones((S, S, 3), np.float32) * np.array([1.0, 1.0, 0.996], np.float32)
    col = art[..., :3] + col * (1 - art[..., 3:4])
    # laminate: a window-light reflection, two hard-ish bands on one slant, very slightly bowed
    t = X * math.cos(0.50) + Y * math.sin(0.50) + 0.0011 * (Y - X) ** 2
    band = (_smooth(t, -37, -35.6) - _smooth(t, -21, -19.6)) * 0.20 + (_smooth(t, -16, -15) - _smooth(t, -11.6, -10.6)) * 0.15
    band *= 1 - 0.55 * _smooth(Y, -30, 60)
    col = col + (1 - col) * band[..., None]
    # the far side of the sheet turns a touch away from the light
    col *= (1 - 0.05 * _smooth(t, 10, 80))[..., None]
    # bevel of the cut: light catches the upper left edge, the lower right falls off
    gy, gx = np.gradient(ndi.gaussian_filter(sd, 0.5 * k))
    n = np.hypot(gx, gy) + 1e-6
    lit = (gx * 0.45 + gy * 0.89) / n        # inward normal against light from the top
    rim = np.clip(1 - sd / (0.75 * k), 0, 1) * (sd > -1)
    col *= (1 - 0.16 * rim * np.clip(-lit, 0, 1))[..., None]
    col *= (1 - 0.05 * rim * np.clip(lit, 0, 1))[..., None]

    lift = np.zeros_like(X)
    flap = None
    if country in FOLD:
        rot = math.radians(ART[country][1])
        ax, ay = FOLD[country]['at'][0] - 56, FOLD[country]['at'][1] - 68
        ax, ay = ax * math.cos(rot) - ay * math.sin(rot), ax * math.sin(rot) + ay * math.cos(rot)
        a = math.radians(FOLD[country]['ang'])
        nx, ny = math.cos(a), math.sin(a)
        d = (X - ax) * nx + (Y - ay) * ny     # beyond the crease when positive
        lift = _smooth(d, -9, 2)
        # flap: the corner rolled back over, seen foreshortened
        src = np.clip(-d, 0, None) * 1.35
        sx = (X + (src - d) * nx) * k + S / 2
        sy = (Y + (src - d) * ny) * k + S / 2
        fm = ndi.map_coordinates(mask, [sy, sx], order=1) * np.clip(-d * k + 0.5, 0, 1)
        fsd = ndi.map_coordinates(sd.astype(np.float32), [sy, sx], order=1)
        r = np.clip(-d / 6, 0, 1)
        tone = 0.80 + 0.20 * np.sin(np.clip(r * 1.15 + 0.12, 0, 1) * math.pi) - 0.05 * r
        tone = tone * (1 - 0.10 * np.clip(1 - fsd / (0.6 * k), 0, 1))
        fcol = tone[..., None] * np.array([1.0, 0.985, 0.955], np.float32)
        # sheet dips into shade just before it rises, then the corner is gone
        keep = np.clip(-d * k + 0.5, 0, 1)
        whole = mask.copy()
        mask = mask * keep
        fs = _shift(ndi.gaussian_filter(fm, 1.1 * k), -0.9 * k, 0.5 * k)
        col *= (1 - 0.42 * np.clip(fs * 1.25, 0, 1))[..., None]
        flap = (fm, fcol)

    # shadow on the page: contact line, then the soft fall-off, light from above and a little left
    sil = mask if flap is None else np.clip(mask + flap[0], 0, 1)
    def cast(blur, dx, dy, al, m=sil):
        return _shift(ndi.gaussian_filter(m, blur * k), dx * k, dy * k) * al
    sh = 1 - (1 - cast(0.55, 0.15, 1.15, 0.50)) * (1 - cast(1.6, 0.5, 2.4, 0.26)) * (1 - cast(4.4, 1.3, 5.2, 0.20))
    if flap is not None:
        under = cast(1.5, 0.2, 0.6, 0.46, whole * _smooth(lift, 0.35, 0.8))
        sh = 1 - (1 - sh) * (1 - under)
    shade = np.array([0.20, 0.13, 0.10], np.float32)
    out = np.zeros((S, S, 4), np.float32)
    out[..., :3] = shade * sh[..., None]; out[..., 3] = sh

    def over(c, a):
        out[..., :3] = c * a[..., None] + out[..., :3] * (1 - a[..., None])
        out[..., 3] = a + out[..., 3] * (1 - a)
    # thickness of the vinyl, visible along the lower edge
    th = np.maximum.reduce([_shift(mask, 0.10 * j * k, 0.24 * j * k) for j in (1, 2, 3)])
    over(np.ones_like(col) * np.array([0.735, 0.715, 0.69], np.float32), th)
    over(col, mask)
    if flap is not None:
        over(flap[1], flap[0])
    return np.clip(out, 0, 1), (x0 + x1) / 2 * k, (y0 + y1) / 2 * k


def draw(canvas, country, cx, cy, size):
    m = canvas.getTotalMatrix()
    s = math.hypot(m.getScaleX(), m.getSkewY())
    out, ox, oy = render(country, s, size)
    arr = np.ascontiguousarray((out * 255 + 0.5).astype(np.uint8))
    img = skia.Image.fromarray(arr, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType, None, True)
    q = 1 / (2 * s)
    # land on whole device pixels so the 2x layer averages down exactly
    left = round((cx - (arr.shape[1] / 2 + ox) * q) * s) / s
    top = round((cy - (arr.shape[0] / 2 + oy) * q) * s) / s
    canvas.drawImageRect(img, skia.Rect.MakeXYWH(left, top, arr.shape[1] * q, arr.shape[0] * q),
                         skia.SamplingOptions(skia.FilterMode.kLinear))


def _page(w, h, scale, items, path):
    surf = skia.Surface(w, h)
    c = surf.getCanvas()
    c.clear(skia.Color(*GROUND))
    c.scale(scale, scale)
    for it in items:
        draw(c, *it)
    surf.makeImageSnapshot().save(path, skia.kPNG)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    _page(1206, 540, 3, [('japan', 70, 90, 114), ('mexico', 201, 90, 114), ('peru', 332, 90, 114)], f'{OUT}/style-b.png')
    _page(900, 900, 6, [('japan', 75, 74, 114)], f'{OUT}/style-b-japan.png')
    for k in ART:
        b = _bounds(k); print(k, 'height at 114 wide: %.1f' % (114 * (b[3] - b[2]) / (b[1] - b[0])))
