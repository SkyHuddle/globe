"""Style C: vintage travel labels. Flat inks on cream paper, one plate printed
about 1 pt off-register. Every label is designed 112 units wide, centred on 0,0."""
import math, os
import skia

FONTS = '/home/user/v2/fonts/static/'
OUT = '/home/user/v2/out/v9/v3/stickers2/'
GROUND = 0xFFF6F1E7
PAPER = 0xFFFFF7E6
EDGE = 0xFFFFFEFA

NAVY, RED, BLUE, PINK = 0xFF17305C, 0xFFE8412C, 0xFF3F93C8, 0xFFFBB4B2
GOLD, GREEN, ROSE = 0xFFFBB62B, 0xFF0C5B4E, 0xFFE93F78
TEAL, PLUM = 0xFF16A095, 0xFF2B2350

U, D, I = skia.PathOp.kUnion_PathOp, skia.PathOp.kDifference_PathOp, skia.PathOp.kIntersect_PathOp


# ---------- geometry helpers ----------
def op(a, b, o):
    r = skia.Op(a, b, o)
    return r if r is not None else a


def union(*ps):
    r = ps[0]
    for p in ps[1:]:
        r = op(r, p, U)
    return r


def poly(pts, r=0):
    """Closed polygon; a vertex may carry its own corner radius as a third value."""
    n = len(pts)
    P = [(p[0], p[1], p[2] if len(p) > 2 else r) for p in pts]
    path = skia.Path()
    for i in range(n):
        x0, y0, _ = P[i - 1]; x1, y1, rad = P[i]; x2, y2, _ = P[(i + 1) % n]
        d0, d2 = math.hypot(x0 - x1, y0 - y1), math.hypot(x2 - x1, y2 - y1)
        k = min(rad, d0 * .5, d2 * .5)
        a = (x1 + (x0 - x1) / d0 * k, y1 + (y0 - y1) / d0 * k)
        b = (x1 + (x2 - x1) / d2 * k, y1 + (y2 - y1) / d2 * k)
        path.moveTo(*a) if i == 0 else path.lineTo(*a)
        if k:
            path.quadTo(x1, y1, *b)
    path.close()
    return path


def rect(l, t, r, b, rad=0):
    p = skia.Path()
    p.addRoundRect(skia.Rect.MakeLTRB(l, t, r, b), rad, rad)
    return p


def oval(cx, cy, a, b=None):
    b = b or a
    p = skia.Path()
    p.addOval(skia.Rect.MakeLTRB(cx - a, cy - b, cx + a, cy + b))
    return p


def move(p, dx=0, dy=0, s=1, rot=0, sx=None):
    m = skia.Matrix()
    m.setScale(sx if sx is not None else s, s)
    m.postRotate(rot)
    m.postTranslate(dx, dy)
    q = skia.Path(p)
    q.transform(m)
    return q


def grow(p, d):
    pt = skia.Paint(Style=skia.Paint.kStrokeAndFill_Style, StrokeWidth=2 * d,
                    StrokeJoin=skia.Paint.kRound_Join)
    q = skia.Path()
    pt.getFillPath(p, q, None, 20)
    return skia.Simplify(q) or q


def ring(p, w):
    pt = skia.Paint(Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeJoin=skia.Paint.kMiter_Join)
    q = skia.Path()
    pt.getFillPath(p, q, None, 20)
    return q


def shrink(p, d):
    return op(p, ring(p, 2 * d), D)


def lettering(word, face, track):
    """Cap height 1, left edge at 0, baseline at y = 0 (y down). Returns path, width."""
    tf = skia.Typeface.MakeFromFile(FONTS + face)
    f = skia.Font(tf, 1000)
    f.setHinting(skia.FontHinting.kNone)
    gl = f.textToGlyphs(word)
    cap = -f.getPath(f.textToGlyphs('H')[0]).computeTightBounds().top()
    x, out = 0, skia.Path()
    for g, w in zip(gl, f.getWidths(gl)):
        p = f.getPath(g)
        if p:
            out.addPath(p, x, 0)
        x += w + track * 1000
    b = out.computeTightBounds()
    out.transform(skia.Matrix.Translate(-b.left(), 0))
    return move(skia.Simplify(out) or out, s=1 / cap), b.width() / cap


def fit(word, face, track, l, r, base, cap):
    p, w = lettering(word, face, track)
    m = skia.Matrix(); m.setScale((r - l) / w, cap); m.postTranslate(l, base)
    p.transform(m)
    return p


def warp(path, f, n=14):
    out = skia.Path()
    V = skia.Path
    for verb, pts in path:
        q = [(p.x(), p.y()) for p in pts]
        if verb == V.kMove_Verb:
            out.moveTo(*f(*q[0]))
        elif verb == V.kClose_Verb:
            out.close()
        elif verb in (V.kLine_Verb, V.kQuad_Verb, V.kCubic_Verb):
            for i in range(1, n + 1):
                t = i / n; s = 1 - t
                if len(q) == 2:
                    c = (s, t)
                elif len(q) == 3:
                    c = (s * s, 2 * s * t, t * t)
                else:
                    c = (s ** 3, 3 * s * s * t, 3 * s * t * t, t ** 3)
                out.lineTo(*f(sum(a * p[0] for a, p in zip(c, q)), sum(a * p[1] for a, p in zip(c, q))))
    out.setFillType(path.getFillType())
    return out


class Label:
    """A stack of flat shapes, each in one ink. The `off` ink is knocked out of the
    others and overprinted slightly out of register, as a loose press would."""
    def __init__(self, outline, off, shift):
        self.outline, self.off, self.shift = outline, off, shift
        self.items, self.clip, self.over = [], None, []

    def add(self, ink, *paths):
        for p in paths:
            self.items.append((op(p, self.clip, I) if self.clip else p, ink))

    def overprint(self, ink, *paths):
        """Dark ink printed last, straight on top of the loose plate (no knock-out)."""
        for p in paths:
            self.over.append((op(p, self.clip, I) if self.clip else p, ink))

    def paint(self, c):
        edge = grow(self.outline, 2.0)
        for dy, blur, a in ((.5, .5, 60), (2.2, 2.6, 46)):
            c.save(); c.translate(0, dy)
            c.drawPath(edge, skia.Paint(AntiAlias=True, Color=skia.Color(58, 40, 24, a),
                       MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur)))
            c.restore()
        c.drawPath(edge, skia.Paint(AntiAlias=True, Color=EDGE))
        plate = skia.Path()
        for p, ink in self.items:
            isoff = ink == self.off
            c.drawPath(p, skia.Paint(AntiAlias=True, Color=PAPER if isoff else ink))
            plate = op(plate, p, U if isoff else D)
        c.save(); c.clipPath(edge, True); c.translate(*self.shift)
        c.drawPath(plate, skia.Paint(AntiAlias=True, Color=self.off, BlendMode=skia.BlendMode.kMultiply))
        c.restore()
        for p, ink in self.over:
            c.drawPath(p, skia.Paint(AntiAlias=True, Color=ink))


# ---------- Japan: oval ----------
def blossom(x, y, r, rot=0):
    out = skia.Path()
    for i in range(5):
        # notched petal pointing up
        p = skia.Path(); p.moveTo(0, 0)
        p.cubicTo(-.16, -.3, -.62, -.66, -.2, -1); p.lineTo(0, -.84); p.lineTo(.2, -1)
        p.cubicTo(.62, -.66, .16, -.3, 0, 0); p.close()
        out = op(out, move(p, rot=rot + 72 * i), U)
    return move(out, x, y, r)


def japan():
    outer = oval(0, 0, 54, 71)
    L = Label(outer, RED, (.95, .6))
    L.add(NAVY, outer)
    L.add(PAPER, ring(oval(0, 0, 51, 68), .8))
    pic = oval(0, 11, 41.5, 52)
    L.add(PAPER, oval(0, 11, 43, 53.5))
    L.clip = pic
    L.add(PINK, pic)
    L.add(RED, oval(-12, -12, 21.5))
    # Fuji: lit left flank, shaded right flank
    fuji = skia.Path(); fuji.moveTo(-60, 45)
    fuji.cubicTo(-28, 34, -10, 8, 1, -17); fuji.lineTo(5, -15.6); fuji.lineTo(9, -17.4); fuji.lineTo(14, -16.4)
    fuji.cubicTo(24, 8, 40, 32, 66, 45); fuji.close()
    snow = poly([(-20, -20), (30, -20), (30, 8), (24, 3), (20.5, 10), (16.5, 2.5), (12.5, 13), (8, 3.5),
                 (3.5, 12), (.5, 4), (-5.5, 13), (-6, 5), (-20, 14)])
    slope = op(fuji, snow, D)
    L.add(BLUE, slope)
    L.add(NAVY, op(slope, poly([(9, -20), (6, -4), (13, 8), (8, 20), (18, 32), (14, 46), (70, 46), (70, -20)]), I))
    L.add(PAPER, op(fuji, snow, I))
    # lake, with the sun lying on it, and mist along the shore
    L.add(NAVY, rect(-60, 44, 60, 70))
    L.add(PAPER, rect(-2, 42.6, 60, 45.4, 1.4), rect(12, 38.2, 60, 40.6, 1.2))
    L.add(PINK, rect(5, 49, 27, 50.8, .9), rect(9, 53, 23, 54.6, .8), rect(12, 56.8, 20, 58.2, .7))
    # pagoda
    px, base = -21, 47
    for i in range(5):
        w, y = 6.4 + i * 1.25, 8 + i * 7.4
        body = 3.2 + i * .8
        L.add(PAPER, rect(px - body, y + 1, px + body, y + 7.4))
        L.overprint(NAVY, rect(px - .9, y + 1, px + .9, y + 7.4), rect(px - body, y + 5.9, px + body, y + 7.4))
        roof = skia.Path(); roof.moveTo(px - w - 2, y + 1.2)
        roof.quadTo(px - body, y - .2, px - body * .55, y - 3.4); roof.lineTo(px + body * .55, y - 3.4)
        roof.quadTo(px + body, y - .2, px + w + 2, y + 1.2); roof.lineTo(px + w, y + 2.7); roof.lineTo(px - w, y + 2.7); roof.close()
        L.overprint(NAVY, roof)
    L.overprint(NAVY, rect(px - .55, -4.5, px + .55, 6), rect(px - 1.7, -.6, px + 1.7, .4), rect(px - 1.4, -2.5, px + 1.4, -1.6))
    # blossom bank
    L.overprint(PINK, union(*[oval(x, y, r) for x, y, r in
                ((-38, 46, 8), (-28, 50, 8.5), (-15, 53.5, 8), (-4, 59, 7), (6, 63.5, 6), (-24, 62, 12), (-8, 67, 9))]))
    for x, y, r, a in ((-24.6, 50.4, 7.2, -10), (-10.8, 57, 5.6, 22)):
        L.overprint(PAPER, blossom(x, y, r, a)); L.overprint(RED, oval(x, y, r * .2))
    L.clip = None
    p, w = lettering('JAPAN', 'MonaSans-SemiExpanded-Bold.ttf', .05)
    # Letters stand square to the curve and swell to fill the crescent.
    A, Bb, ox, oy = 45, 56, 49, 65.8
    span, N = .98, 400
    tab, acc, last = [], 0, None
    for k in range(N + 1):
        t = -span + 2 * span * k / N
        q = (A * math.sin(t), 11 - Bb * math.cos(t))
        acc += math.dist(q, last) if last else 0
        last = q; tab.append((acc, t))

    def f(x, y):
        d = max(0, min(1, x / w)) * acc
        k = min(range(0, N + 1), key=lambda n: abs(tab[n][0] - d))
        k0 = max(0, min(N - 1, k - (tab[k][0] > d)))
        (d0, t0), (d1, t1) = tab[k0], tab[k0 + 1]
        t = t0 + (t1 - t0) * (d - d0) / (d1 - d0)
        qx, qy = A * math.sin(t), 11 - Bb * math.cos(t)
        nx, ny = math.sin(t) / A, -math.cos(t) / Bb
        n = math.hypot(nx, ny); nx, ny = nx / n, ny / n
        a = (nx / ox) ** 2 + (ny / oy) ** 2; b = 2 * (qx * nx / ox ** 2 + qy * ny / oy ** 2)
        cc = (qx / ox) ** 2 + (qy / oy) ** 2 - 1
        h = (-b + math.sqrt(b * b - 4 * a * cc)) / (2 * a)
        u = min(h, .5 * h + 7.6); z = (h - u) / 2 + u * -y
        return qx + nx * z, qy + ny * z
    L.add(PAPER, warp(p, f))
    return L


# ---------- Mexico: lozenge ----------
def mexico():
    base = skia.Path(); bow = 7
    pts = [(0, -73), (54.5, 0), (0, 73), (-54.5, 0)]
    base.moveTo(*pts[0])
    for k in range(4):
        (x0, y0), (x1, y1) = pts[k], pts[(k + 1) % 4]
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2; n = math.hypot(mx, my)
        base.quadTo(mx + mx / n * bow * 2, my + my / n * bow * 2, x1, y1)
    base.close()
    outer = grow(shrink(base, 3), 3)

    def loz(d):
        return shrink(outer, d)
    # name banner cut like papel picado
    t, b, hw, n = -1, 27, 54, 9
    ban = skia.Path(); ban.moveTo(-hw, t); ban.lineTo(hw, t); ban.lineTo(hw, b)
    s = 2 * hw / n
    for i in range(n):
        x = hw - i * s
        ban.cubicTo(x, b + 6.4, x - s, b + 6.4, x - s, b)
    ban.close()
    L = Label(union(outer, ban), ROSE, (-.9, .65))
    L.add(GREEN, outer)
    L.add(PAPER, loz(4.2))
    L.clip = loz(5.5)
    L.add(GOLD, L.clip)
    sx, sy = 0, -33
    for i in range(12):
        a, h = math.radians(i * 30 + 15), math.radians(7.5)
        L.add(ROSE, poly([(sx, sy), (sx + 90 * math.cos(a - h), sy + 90 * math.sin(a - h)),
                          (sx + 90 * math.cos(a + h), sy + 90 * math.sin(a + h))]))
    L.add(PAPER, oval(sx, sy, 17.5)); L.add(ROSE, oval(sx, sy, 14.6))
    # pyramid, counterchanged: cream in the light, green in the shade
    hs, y = 6.1, 0
    for i in range(5):
        w = 41 - i * 6.6; y0 = -1 - i * hs
        L.add(PAPER, poly([(-w, y0), (w, y0), (w - 2.2, y0 - hs), (-w + 2.2, y0 - hs)]))
        L.add(GREEN, poly([(0, y0), (w, y0), (w - 2.2, y0 - hs), (0, y0 - hs)]))
        L.add(GREEN, rect(-w + 1.8, y0 - hs + 1.1, 0, y0 - hs + 2.1))
        L.add(PAPER, rect(0, y0 - hs + 1.1, w - 1.8, y0 - hs + 2.1))
    top = -1 - 5 * hs
    L.add(PAPER, rect(-8.5, top - 6.5, 0, top)); L.add(GREEN, rect(0, top - 6.5, 8.5, top))
    L.add(GREEN, rect(-10, top - 8.6, 10, top - 6.3)); L.add(ROSE, rect(-2.6, top - 4.6, 2.6, top))
    L.add(ROSE, poly([(-7.4, 0), (7.4, 0), (4.4, top), (-4.4, top)]))
    for i in range(10):
        yy = -2.6 - i * 3.05; w = 5.9 - i * .28
        L.add(PAPER, rect(-w, yy - .55, w, yy + .55))
    # agave in the lower point
    L.add(PAPER, rect(-60, 27, 60, 80))
    L.add(GOLD, rect(-60, 27, 60, 80))
    ax, ay = 0, 68

    def leaf(deg, ln, wd):
        p = skia.Path(); p.moveTo(-wd * .5, 0)
        p.cubicTo(-wd * 1.3, -ln * .35, -wd * .9, -ln * .7, 0, -ln)
        p.cubicTo(wd * .9, -ln * .7, wd * 1.3, -ln * .35, wd * .5, 0); p.close()
        h = skia.Path(); h.moveTo(-wd * .1, -ln * .12)
        h.quadTo(-wd * 1.15, -ln * .5, -wd * .08, -ln * .86); h.quadTo(-wd * .5, -ln * .5, -wd * .1, -ln * .12); h.close()
        return move(p, ax, ay, rot=deg), move(h, ax, ay, rot=deg)
    for deg, ln, wd in ((-40, 32, 3), (40, 32, 3), (-20.5, 36, 3.4), (20.5, 36, 3.4), (0, 37, 3.8)):
        full, vein = leaf(deg, ln, wd)
        L.add(GREEN, full); L.add(PAPER, vein)
    L.clip = None
    L.add(PAPER, grow(ban, 1.1)); L.add(GREEN, ban)
    for i in range(n):
        x = -hw + s * (i + .5)
        L.add(PAPER, poly([(x, 25.2), (x + 2.1, 27.6), (x, 30), (x - 2.1, 27.6)]))
    L.add(PAPER, rect(-hw + 2.5, 1.2, hw - 2.5, 2))
    L.add(PAPER, fit('MEXICO', 'MonaSans-Normal-Bold.ttf', .045, -48, 48, 22.6, 17.8))
    return L


# ---------- Peru: arch ----------
def llama():
    body = poly([(-11.5, 0, .8), (-11.8, -18, 2), (-14.6, -26, 6), (-12.8, -43, 2), (-14.6, -45, 1), (-21.4, -44.8, 2.4),
                 (-22.2, -50.2, 2.6), (-15.4, -54.6, 3), (-14, -55), (-15.4, -59.4, 2.4), (-13, -63.4, .7), (-11.2, -59.6, 2.4), (-11, -56.2),
                 (-9.4, -56.2), (-9.6, -59.8, 2.4), (-6.8, -63.6, .7), (-5.4, -59, 2.4), (-6, -54, 2),
                 (-3.6, -50, 3), (-2.6, -37, 6), (3, -34, 5), (16, -35, 7), (20, -32, 2), (23.6, -33.4, 1.5), (24.6, -29, 2.5),
                 (20.6, -24, 3), (17.6, -13, 2), (18, 0, .8), (13, 0, .8), (11.8, -14, 2.4),
                 (-5, -14.6, 2.4), (-6.4, 0, .8)])
    far = union(poly([(-3.8, 0, .8), (-4.6, -17), (.4, -17), (.6, 0, .8)]), poly([(6, 0, .8), (5.4, -17), (10.4, -17), (10.6, 0, .8)]))
    return body, far


def peru():
    def arch(d, bot=70, r=3):
        a, p = 53 - d, skia.Path()
        t, b = -71 + d, bot - d
        p.moveTo(-a, b - r); p.lineTo(-a, t + a); p.arcTo(skia.Rect.MakeLTRB(-a, t, a, t + 2 * a), 180, 180, False)
        p.lineTo(a, b - r); p.quadTo(a, b, a - r, b); p.lineTo(-a + r, b); p.quadTo(-a, b, -a, b - r); p.close()
        return p
    outer = arch(0, r=4)
    L = Label(outer, RED, (.9, -.65))
    L.add(PLUM, outer)
    L.add(PAPER, op(arch(4.6, r=2), rect(-60, -80, 60, 34), I))
    pic = op(arch(5.9, r=1), rect(-60, -80, 60, 34), I)
    L.clip = pic
    L.add(GOLD, pic)
    L.add(RED, oval(-19, -30, 13))
    # far range
    L.add(RED, poly([(-60, 6), (-44, -9, 2), (-34, 0), (-26, -6, 2), (-10, 12), (0, 40), (-60, 40)]))
    # the horn of the mountain
    peak = poly([(-34, 30), (-20, 4, 6), (-9, -14, 5), (-4, -36, 6), (3, -53, 6), (11, -55, 6), (18, -38, 5), (25, -20, 5),
                 (36, 4, 8), (56, 24), (56, 40), (-34, 40)])
    L.add(TEAL, peak)
    L.add(PLUM, op(peak, poly([(8, -60), (6, -44), (12, -33), (7, -20), (16, -8), (11, 6), (22, 20), (20, 42), (70, 42), (70, -60)]), I))
    L.add(PLUM, poly([(-3, -30), (1, -24), (-4, -10), (-1, 0), (-10, 12), (-8, -4), (-5, -14)]))
    L.add(TEAL, poly([(20, -22), (24, -16), (22, -6), (30, 6), (26, 12), (18, -6)]))
    # cloud bars
    L.add(PAPER, rect(-60, -4.4, -31, -.8, 1.8), rect(-41, -1.6, -20, 1.6, 1.6), rect(28, -34, 60, -30.2, 1.9), rect(36, -31, 60, -27.6, 1.7))
    # terraces
    for x, y, k in ((-39.6, 17.4, 1.15), (-28, 16.4, .95)):
        L.add(PAPER, move(poly([(-4, 0), (-4, -5), (0, -9.4), (4, -5), (4, 0)]), x, y, k))
        L.add(PLUM, move(poly([(-1.5, 0), (-1, -3.8), (1, -3.8), (1.5, 0)]), x, y, k))
    for i in range(6):
        cy = 57 + i * 4.3
        L.add(PLUM if i else TEAL, oval(-26, cy, 66, 42))
        L.add(GOLD if i == 2 else TEAL, oval(-26, cy + 1.2, 66, 42))
    L.add(PAPER, rect(-60, 32.8, 60, 34))
    L.clip = None
    lam, far = llama()
    tr = lambda p: move(p, 20, 33, .98)
    L.add(PLUM, tr(far)); L.add(PAPER, tr(lam))
    blanket = poly([(-2.4, -40), (12.6, -40), (13.2, -20), (-1.8, -20)])
    L.add(RED, tr(op(blanket, lam, I)), tr(op(lam, poly([(-20, -39.4), (0, -36.8), (0, -33.6), (-20, -36.2)]), I)))
    L.add(PAPER, tr(rect(-3, -23.4, 14, -22.2)))
    for x in (3, 9.2):
        L.add(GOLD, tr(poly([(x - 2.7, -28.6), (x, -32.2), (x + 2.7, -28.6), (x, -25)])))
    L.add(PLUM, tr(oval(-15.6, -50.8, 1)))
    # name panel
    L.add(PAPER, fit('PERU', 'MonaSans-Expanded-Bold.ttf', .04, -42.5, 42.5, 60.6, 21))
    return L


LABELS = {}


def draw(canvas, country, cx, cy, size):
    if country not in LABELS:
        LABELS[country] = {'japan': japan, 'mexico': mexico, 'peru': peru}[country]()
    canvas.save()
    canvas.translate(cx, cy)
    canvas.scale(size / 112, size / 112)
    LABELS[country].paint(canvas)
    canvas.restore()


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    s = skia.Surface(1206, 540); c = s.getCanvas(); c.clear(GROUND); c.scale(3, 3)
    for n, x in (('japan', 70), ('mexico', 201), ('peru', 332)):
        draw(c, n, x, 90, 114)
    s.makeImageSnapshot().save(OUT + 'style-c.png', skia.kPNG)
    s = skia.Surface(900, 900); c = s.getCanvas(); c.clear(GROUND)
    draw(c, 'japan', 450, 445, 620)
    s.makeImageSnapshot().save(OUT + 'style-c-japan.png', skia.kPNG)
