"""Style D, "Puffy 3D": inflated, heat-sealed vinyl stickers.

Every part is a mask -> an inflated height field (screened Poisson "balloon") -> normals -> studio shading
(tone ramp, softbox reflection, rim bounce) and is laid over the parts below with a real contact shadow.
draw(canvas, country, cx, cy, size): canvas is scaled so 1 unit = 1 pt; size = sticker width in pt."""
import math, os
from functools import lru_cache
import numpy as np, skia
from scipy import ndimage as nd
from scipy.sparse import diags
from scipy.sparse.linalg import spsolve

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, '..', 'fonts', 'static', 'MonaSans-%s-Bold.ttf')
OUT = '/home/user/v2/out/v9/v3/stickers2'
GROUND = 0xFFF6F1E7
W0 = 112.0                       # design width in pt
BX, BY = 66, 92                  # half extents of the design canvas

# ---------------------------------------------------------------- colour: (shade, base, light)
def hx(s): return np.array([int(s[i:i + 2], 16) / 255 for i in (0, 2, 4)])
C = dict(
    white=('CFC3D6', 'FFFDF9', 'FFFFFF'),
    cream=('E0A77F', 'FFEFD6', 'FFFBF2'),
    wool=('CF8A5C', 'FFE3BC', 'FFF6E4'),
    snow=('8E8AE6', 'EFEDFF', 'FFFFFF'),
    coral=('BF2A3C', 'FF6A5A', 'FF9A86'),
    red=('B71F3A', 'FA4B4B', 'FF8372'),
    sun=('E5811A', 'FFC53D', 'FFE27C'),
    green=('0C8A62', '34D17F', '83EBA8'),
    leaf=('0A7460', '1FB878', '63DBA0'),
    violet=('5340C4', '9B8CFF', 'C3B9FF'),
    indigo=('36279E', '6F5CF0', 'A094FF'),
    pink=('CC2F7C', 'FF7AB8', 'FFB0D5'),
    rose=('A81465', 'F2489B', 'FF8DC4'),
    toffee=('A24A2E', 'E88C55', 'FFB685'),
    ink=('1C1038', '35235C', '6A56A0'),
)
C = {k: tuple(hx(c) for c in v) for k, v in C.items()}

# ---------------------------------------------------------------- shapes
def blob(pts, tension=0.5):
    """Closed Catmull-Rom through pts."""
    p = skia.Path(); n = len(pts); k = tension / 3 * 2
    p.moveTo(*pts[0])
    for i in range(n):
        a, b, c, d = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        p.cubicTo(b[0] + (c[0] - a[0]) * k / 2, b[1] + (c[1] - a[1]) * k / 2,
                  c[0] - (d[0] - b[0]) * k / 2, c[1] - (d[1] - b[1]) * k / 2, *c)
    p.close(); return p

def poly(pts):
    p = skia.Path(); p.addPoly([skia.Point(*q) for q in pts], True); return p

def oval(x, y, rx, ry=None, rot=0):
    ry = ry or rx; p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(-rx, -ry, rx, ry))
    m = skia.Matrix(); m.setRotate(rot); m.postTranslate(x, y); p.transform(m); return p

def tube(pts, w, bend=9):
    """Round-capped line through pts with rounded corners."""
    c = skia.Path(); c.moveTo(*pts[0])
    for i in range(1, len(pts) - 1): c.arcTo(skia.Point(*pts[i]), skia.Point(*pts[i + 1]), bend)
    c.lineTo(*pts[-1])
    pn = skia.Paint(Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeCap=skia.Paint.kRound_Cap)
    o = skia.Path(); pn.getFillPath(c, o); return o

def pill(w, h, cx, cy, rot):
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), h / 2, h / 2)
    m = skia.Matrix(); m.setRotate(rot); m.postTranslate(cx, cy); p.transform(m); return p

def letters(txt, px, cx, cy, rot, track=0.6, width='SemiExpanded', fat=0.9):
    f = skia.Font(skia.Typeface.MakeFromFile(FONT % width), px); f.setHinting(skia.FontHinting.kNone); f.setSubpixel(True)
    g = f.textToGlyphs(txt); adv = f.getWidths(g); ps = f.getPaths(g)
    total = sum(adv) + track * (len(txt) - 1); x = -total / 2; out = []
    cap = f.getMetrics().fCapHeight
    pn = skia.Paint(Style=skia.Paint.kStrokeAndFill_Style, StrokeWidth=fat, StrokeJoin=skia.Paint.kRound_Join)
    for p, a in zip(ps, adv):
        q = skia.Path(); pn.getFillPath(p, q)
        m = skia.Matrix(); m.setTranslate(x, cap / 2); m.postRotate(rot); m.postTranslate(cx, cy)
        q.transform(m); out.append(q); x += a + track
    return out

def part(path, col, puff=0.62, cap=9.0, rnd=0.8, sh=1.0, wr=0.0, slab=None, gl=1.0):
    return dict(path=path, col=col, puff=puff, cap=cap, rnd=rnd, sh=sh, wr=wr, slab=slab, gl=gl)

# ---------------------------------------------------------------- the three stickers
def tag(txt, col, px, w, cy, rot, h=31):
    a, e = math.radians(rot), (w - h) / 2; dx, dy = e * math.cos(a), e * math.sin(a)
    return [part(pill(w, h, 0, cy, rot), col, puff=.62, cap=12, sh=1.25, slab=(-dx, cy - dy, dx, cy + dy, h / 2), wr=.35)] + \
           [part(l, 'cream', puff=.95, cap=6, rnd=.45, sh=.8, gl=1) for l in letters(txt, px, 0, cy, rot)]

def union(*ps):
    o = ps[0]
    for p in ps[1:]: o = skia.Op(o, p, skia.PathOp.kUnion_PathOp)
    return o

def japan():
    P = [part(oval(26, -38, 25.5), 'red', puff=.6, cap=40, wr=.35)]
    P.append(part(blob([(-51, 42), (-49, 29), (-37, 11), (-26, -12), (-18, -38), (-13, -53), (-3, -56), (7, -53), (13, -38),
                        (21, -12), (32, 11), (45, 29), (49, 42), (0, 45)]), 'violet', puff=.6, cap=26, wr=.6))
    P.append(part(blob([(-17, -51), (-12, -58), (-4, -58.5), (6, -61), (13, -53), (18, -36), (25, -18), (21, -9), (14, -15), (9, -19),
                        (4, -11), (-1, -2), (-7, -9), (-11, -18), (-17, -11), (-24, -5), (-31, -10), (-29, -20), (-22, -37)]),
                  'snow', puff=.72, cap=16, rnd=.9, sh=1.15, wr=.35))
    bx, by, r = -34, 25, 9.6
    for i in (2, 3, 1, 4, 0):
        a = math.radians(-90 + 72 * i + 10)
        P.append(part(oval(bx + r * math.cos(a), by + r * math.sin(a), 8.8, 7.8, math.degrees(a)), 'pink', puff=.7, cap=12, sh=.7))
    P.append(part(oval(bx, by, 5.2), 'sun', puff=.75, sh=.7))
    return P + tag('JAPAN', 'coral', 22.5, 103, 52, -3)

def mexico():
    P = []
    sx, sy, pts = 22, -31, []
    for i in range(20):
        a = math.pi * 2 * i / 20 + .16; q = 30.5 if i % 2 == 0 else 22.5
        pts.append((sx + q * math.cos(a), sy + q * math.sin(a)))
    P.append(part(blob(pts, .8), 'sun', cap=30, rnd=1.6, wr=.2))
    P.append(part(tube([(-10, 6), (-39, 6), (-39, -19)], 18, 10), 'green', puff=.7, cap=14, wr=.2))
    P.append(part(tube([(4, -4), (35, -4), (35, -23)], 16.5, 10), 'green', puff=.7, cap=14, wr=.2))
    for sg in (-1, 1):                                                     # three fat ribs
        P.append(part(blob([(-4 + sg * q, y) for q, y in ((4, 30), (2, -4), (4, -38), (11, -52), (18, -38), (22.5, -6), (20, 30))]),
                      'green', puff=.72, cap=14, sh=.8))
    P.append(part(blob([(-14, 30), (-16.5, -4), (-14, -42), (-4, -61), (6, -42), (8.5, -4), (6, 30)]), 'green', puff=.72, cap=14, sh=1))
    for a in (-56, 56, 0):
        r = math.radians(a - 90)
        P.append(part(oval(-4 + 7.5 * math.cos(r), -59 + 7.5 * math.sin(r), 8.2, 6, a - 90), 'pink', puff=.72, cap=12, sh=.7))
    P.append(part(blob([(-37, 26), (37, 26), (34, 50), (25, 72), (-25, 72), (-34, 50)], .3), 'coral', cap=22, sh=1, wr=.3))
    P.append(part(pill(86, 15.5, 0, 23, 0), 'coral', cap=12, sh=1, wr=.3))
    return P + tag('MEXICO', 'indigo', 20.5, 104, 49, 3)

def peru():
    P = []
    # one steep green peak with a shoulder, and the farming terraces stepping down in front of it
    P.append(part(blob([(-6, 34), (-1, -6), (6, -36), (14, -56), (23, -64), (32, -58), (36, -42), (42, -27), (49, -16), (51, 6),
                        (51, 40)]), 'leaf', puff=.62, cap=22, wr=.4))
    for x0, x1, y0 in ((8, 43, -1), (0, 47.5, 13), (-40, 52, 27)):
        P.append(part(poly([(x0, y0), (x1, y0 - 1), (x1 + .5, 46), (x0, 46)]), 'green', puff=.66, cap=11, rnd=3, sh=.9, wr=.2))
    for x in (23, -7): P.append(part(tube([(x, 14), (x, 37)], 11), 'toffee', cap=8, sh=.7))
    P.append(part(oval(30, -7, 8.5, 7, -40), 'wool', puff=.7, cap=12, sh=.8))
    for x in (13, -19): P.append(part(tube([(x, 14), (x, 38)], 12.5), 'wool', puff=.7, cap=10, sh=.8))
    wool = [oval(*q) for q in ((-25, 3, 10), (-20, 13, 9.5), (-8, 17, 9), (4, 17, 9), (16, 14, 9.5), (24, 5, 9.5), (22, -5, 9),
                               (10, -8, 9), (-3, -8, 9), (-14, -8, 10), (-28, -10, 9.5), (-22, -21, 9.5), (-31, -26, 9.5), (-26, -36, 10))]
    P.append(part(union(oval(-1, 4, 24, 14), tube([(-20, 4), (-28, -40)], 18), *wool), 'wool', puff=.72, cap=13, rnd=.9, wr=.25, sh=1))
    P.append(part(oval(-34, -61, 4.8, 9, -10), 'wool', puff=.7, cap=8, sh=.7))
    P.append(part(oval(-20, -61, 4.8, 9, 14), 'wool', puff=.7, cap=8, sh=.7))
    P.append(part(oval(-29, -44, 14.5, 13), 'wool', puff=.68, cap=20, sh=1))
    P.append(part(union(oval(-32, -56, 5.5), oval(-24.5, -57, 5.8), oval(-28, -60, 5.5)), 'toffee', puff=.75, cap=9, sh=.7))
    P.append(part(oval(-39.5, -39, 10, 8, -8), 'toffee', puff=.7, cap=14, sh=.8))
    P.append(part(oval(-26.5, -46, 2.7, 3.3), 'ink', puff=.85, sh=.3))
    P.append(part(blob([(-7, -19), (13, -19), (18, 0), (17, 13), (4, 16), (-9, 13), (-11, 0)], .4), 'violet', puff=.66, cap=16, sh=1, wr=.3))
    P.append(part(tube([(-9, -1), (16, -1)], 7), 'sun', puff=.75, cap=6, sh=.6))
    return P + tag('PERU', 'rose', 22.5, 94, 53, -3)

STICKERS = dict(japan=japan, mexico=mexico, peru=peru)

def fitted(parts, w=104, h=144):
    """Centre the artwork (its 4 pt rim comes on top) and keep it inside w x h pt."""
    b = union(*[p['path'] for p in parts]).computeTightBounds(); q = min(1, w / b.width(), h / b.height())
    m = skia.Matrix(); m.setTranslate(-b.centerX(), -b.centerY()); m.postScale(q, q)
    for p in parts:
        p['path'].transform(m)
        if p['slab']:
            x0, y0, x1, y1, rad = p['slab']; a, e = m.mapXY(x0, y0), m.mapXY(x1, y1)
            p['slab'] = (a.x(), a.y(), e.x(), e.y(), rad * q)
    return parts

# ---------------------------------------------------------------- engine
def sstep(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)

def raster(path, k, rnd):
    w, h = int(round(2 * BX * k)), int(round(2 * BY * k))
    a = np.zeros((h, w), np.uint8); s = skia.Surface.MakeRasterDirect(skia.ImageInfo.MakeA8(w, h), a, w)
    c = s.getCanvas(); c.scale(k, k); c.translate(BX, BY); c.drawPath(path, skia.Paint(AntiAlias=True)); s.flushAndSubmit()
    m = a.astype(np.float32) / 255
    if rnd: m = np.clip((nd.gaussian_filter(m, rnd * k) - .5) * rnd * k * 2.2 + .5, 0, 1)   # squishy corners
    return m

def inflate(m, k, cap, slab=None, org=(0, 0)):
    """Balloon height (pt) of mask m: solves lap(u) - u/cap^2 = -1, h = 2 sqrt(u)."""
    hard = m > .5; (d, (iy, ix)) = nd.distance_transform_edt(hard, return_indices=True)
    d = np.maximum(d - (.5 - m[iy, ix]) / .85, 0) / k                      # sub-pixel edge from the antialiased value
    d = nd.gaussian_filter(d, .10 * k)
    if slab:                                                               # the name pill: exact distance, exact dome
        x0, y0, x1, y1, rad = slab
        Y, X = np.mgrid[0:m.shape[0], 0:m.shape[1]]
        X = (X + org[1] + .5) / k - BX - x0; Y = (Y + org[0] + .5) / k - BY - y0; vx, vy = x1 - x0, y1 - y0
        t = np.clip((X * vx + Y * vy) / (vx * vx + vy * vy), 0, 1)
        d = np.clip(rad - np.hypot(X - t * vx, Y - t * vy), 0, rad)
        return 2 * cap * np.sqrt(np.maximum(1 - np.cosh((rad - d) / cap) / math.cosh(rad / cap), 0))
    f = max(1, int(math.ceil(max(m.shape) / 300)))
    H, W = [(q + f - 1) // f + 2 for q in m.shape]
    pad = np.zeros((H * f, W * f), np.float32); pad[f:f + m.shape[0], f:f + m.shape[1]] = m
    lo = pad.reshape(H, f, W, f).mean((1, 3)); inside = lo > .5
    if inside.sum() < 9: return d
    idx = -np.ones(lo.shape, int); idx[inside] = np.arange(inside.sum()); n = inside.sum(); s = f / k
    ys, xs = np.nonzero(inside); from scipy.sparse import coo_matrix
    r, c, v = [np.arange(n)], [np.arange(n)], [np.full(n, 4 + s * s / cap ** 2)]
    for dy, dx in ((0, 1), (1, 0), (0, -1), (-1, 0)):
        j = idx[ys + dy, xs + dx]; ok = j >= 0; r.append(np.arange(n)[ok]); c.append(j[ok]); v.append(np.full(ok.sum(), -1.))
    A = coo_matrix((np.concatenate(v), (np.concatenate(r), np.concatenate(c))), (n, n)).tocsc()
    u = np.zeros(lo.shape); u[inside] = spsolve(A, np.full(n, s * s))
    dl = np.maximum(nd.distance_transform_edt(inside), .5) * s
    ratio = np.where(inside, u / dl, 0); w = inside.astype(float)
    ratio = nd.gaussian_filter(ratio, 3) / np.maximum(nd.gaussian_filter(w, 3), 1e-3)     # hides the coarse grid's stairs
    yy = (np.arange(m.shape[0]) + f + .5) / f - .5; xx = (np.arange(m.shape[1]) + f + .5) / f - .5
    G = np.meshgrid(yy, xx, indexing='ij')
    U = nd.map_coordinates(u, G, order=3); R = nd.map_coordinates(ratio, G, order=3)
    t = sstep(2 * s, 7 * s, d)
    return 2 * np.sqrt(np.maximum(nd.gaussian_filter(R * d * (1 - t) + np.maximum(U, 0) * t, .07 * k), 0)) * hard

def pucker(m, k, seed):
    """Heat-seal creases: noise read at the nearest edge point, fading inward."""
    d, (iy, ix) = nd.distance_transform_edt(m > .5, return_indices=True); d = d / k
    rng = np.random.default_rng(seed); g = rng.standard_normal((int(m.shape[0] / k / 2.6) + 6, int(m.shape[1] / k / 2.6) + 6))
    n = nd.map_coordinates(nd.gaussian_filter(g, .55), [iy / k / 2.6 + 2, ix / k / 2.6 + 2], order=3)
    n = np.maximum(n - .12, 0) * 1.8                                       # a few pinches, not a comb
    return -nd.gaussian_filter(n * np.exp(-d / 3.2) * (1 - np.exp(-d / 1.1)), .32 * k)

LK = np.array([-.46, -.62, .64]); LK = LK / np.linalg.norm(LK)
def shade(h, k, col, gl):
    gy, gx = np.gradient(h, 1 / k); iz = 1 / np.sqrt(1 + gx * gx + gy * gy)
    nx, ny, nz = -gx * iz, -gy * iz, iz
    sh, ba, li = C[col]
    ndl = nx * LK[0] + ny * LK[1] + nz * LK[2]
    lo, hi = sstep(-.35, .60, ndl)[..., None], sstep(.62, 1.0, ndl)[..., None]
    rgb = sh + (ba - sh) * lo; rgb = rgb + (li - rgb) * hi * .85
    # light bounced off the page into the lower-right rim
    b = sstep(.62, .95, nx * .55 + ny * .80) * sstep(.05, .35, nz)
    rgb = rgb + (li - rgb) * (b * .42)[..., None]
    # softbox: a rounded window in normal space gives the crisp vinyl glint
    u = -(nx * .60 + ny * .80); v = nx * .80 - ny * .60
    e = .035
    win = sstep(.50 - e, .50 + e, u) * (1 - sstep(.70 - e, .70 + e, u)) * sstep(-.46 - e, -.46 + e, v) * (1 - sstep(.60 - e, .60 + e, v))
    bar = 1 - .55 * np.exp(-((v + .02) / .035) ** 2)                      # window mullion, just visible
    broad = sstep(.12, .62, u) * (1 - sstep(.5, .95, np.abs(v)))
    a = np.clip(win * bar * .92 * gl + broad * .16, 0, 1)[..., None]
    return rgb + (1 - rgb) * a

def over(dst, rgb, a): return dst * (1 - a[..., None]) + rgb * a[..., None]

@lru_cache(maxsize=16)
def render(country, scale):
    """Premultiplied RGBA float array of the sticker, `scale` px per design pt."""
    ss = max(2, int(math.ceil(11 / scale))); k = scale * ss
    parts = fitted(STICKERS[country]())
    ms = [raster(p['path'], k, p['rnd']) for p in parts]
    un = np.max(ms, 0)
    # white plastic backing: 4 pt outset with the tight notches filled
    rim, fill = 4.0, 5.0
    big = nd.distance_transform_edt(un < .5) <= (rim + fill) * k
    base = (nd.distance_transform_edt(big) > fill * k)
    base = np.clip((nd.gaussian_filter(nd.binary_fill_holes(base).astype(np.float32), .5 * k) - .5) * k + .5, 0, 1)
    hb = inflate(base, k, 2.6) * .62 + .16 * pucker(base, k, 5)
    img = shade(hb, k, 'white', .8)
    def drop(img, m, s):
        tight = nd.gaussian_filter(nd.shift(m, (.5 * k, .35 * k), order=1), .55 * k)
        soft = nd.gaussian_filter(nd.shift(m, (2.0 * k, 1.4 * k), order=1), 1.7 * k)
        a = np.clip(.42 * tight + .40 * soft, 0, .8) * s
        return img * (1 - a[..., None] * (1 - np.array([.42, .20, .50])))
    for i, (p, m) in enumerate(zip(parts, ms)):
        ys, xs = np.nonzero(m > 0); q = int(6 * k)
        y0, y1, x0, x1 = max(ys.min() - q, 0), ys.max() + q, max(xs.min() - q, 0), xs.max() + q
        sl = (slice(y0, y1), slice(x0, x1)); mm = m[sl]; sub = drop(img[sl], mm, p['sh'])
        h = inflate(mm, k, p['cap'], p['slab'], (y0, x0)) * p['puff']
        if p['wr']: h = h + .3 * p['wr'] * pucker(mm, k, 11 + i)
        img[sl] = over(sub, shade(h, k, p['col'], p['gl']), mm)
    # contact shadow on the page
    cs = .34 * nd.gaussian_filter(nd.shift(base, (.8 * k, .5 * k), order=1), .7 * k) + \
         .26 * nd.gaussian_filter(nd.shift(base, (3.2 * k, 2.0 * k), order=1), 2.4 * k) + \
         .20 * nd.gaussian_filter(base, 1.1 * k)
    a = base + (1 - base) * cs; rgb = img * base[..., None] + ((1 - base) * cs)[..., None] * np.array([.28, .16, .22])
    o = np.dstack([rgb, a]); H, W = o.shape[0] // ss, o.shape[1] // ss
    return np.clip(o[:H * ss, :W * ss].reshape(H, ss, W, ss, 4).mean((1, 3)), 0, 1)

def draw(canvas, country, cx, cy, size):
    m = canvas.getTotalMatrix(); s = m.getScaleX() * size / W0
    o = render(country, round(s, 4)); px = (o * 255 + .5).astype(np.uint8)
    im = skia.Image.fromarray(px.copy(), skia.ColorType.kRGBA_8888_ColorType, skia.AlphaType.kPremul_AlphaType)
    c = m.mapXY(cx, cy)
    canvas.save(); canvas.resetMatrix()                                    # pixel-aligned, no resampling
    canvas.drawImage(im, round(c.x() - px.shape[1] / 2), round(c.y() - px.shape[0] / 2)); canvas.restore()

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    s = skia.Surface(1206, 540); c = s.getCanvas(); c.clear(GROUND); c.scale(3, 3)
    for n, x in (('japan', 70), ('mexico', 201), ('peru', 332)): draw(c, n, x, 90, W0)
    s.makeImageSnapshot().save(OUT + '/style-d.png', skia.kPNG)
    s = skia.Surface(900, 900); c = s.getCanvas(); c.clear(GROUND)
    draw(c, 'japan', 450, 450, 640)
    s.makeImageSnapshot().save(OUT + '/style-d-japan.png', skia.kPNG)
