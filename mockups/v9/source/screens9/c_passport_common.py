"""Shared pieces for the three passport ideas (round v4): cached vinyl stickers, hand-stuck wall, backing paper, a marker hand."""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9']
from p4_booklet_common import *
from scipy import ndimage
from functools import lru_cache
from kit.nav import dark_glass
OUT = '/mnt/project-files/mockups/v4/passport/'; SC = '/home/user/v2/out/v9/stickers/9/'
LIN = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear); BOX = 1.5       # cached square is 1.5 x sticker width
BACK, BACK_LINE = 0xFFE9EEF3, 0xFFB9C4D0

@lru_cache(None)
def body(k):
    """The die-cut sticker without its baked shadow (own shadow is drawn to suit its height), mipmapped."""
    a = skia.Image.open(SC + f'st_{k}.png').toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType).copy()
    al = a[..., 3].astype(np.float32); a[..., 3] = (np.clip((al - 190) / 55, 0, 1) * 255).astype(np.uint8)
    return skia.Image.fromarray(np.ascontiguousarray(a), colorType=skia.kRGBA_8888_ColorType).withDefaultMipmaps()

def bbox(k): a = body(k).toarray()[..., 3] > 128; ys, xs = np.nonzero(a.any(1))[0], np.nonzero(a.any(0))[0]; return [v / 600 - .75 for v in (xs[0], ys[0], xs[-1], ys[-1])]    # in sticker widths, from the centre

def cast_shadow(c, k, dst, dx, dy, blur, alpha):
    p = skia.Paint(AntiAlias=True, ImageFilter=skia.ImageFilters.Blur(blur, blur), ColorFilter=skia.ColorFilters.Blend(T.rgba(T.BLACK, alpha), skia.BlendMode.kSrcIn))
    c.save(); c.translate(dx, dy); c.drawImageRect(body(k), dst, LIN, p); c.restore()

def stick(c, k, cx, cy, w, tilt=0, lift=0.):
    """lift 0 = stuck flat (thin contact shadow); 1 = held above the page."""
    n = w * BOX; r = skia.Rect.MakeXYWH(-n / 2, -n / 2, n, n); a = math.radians(-tilt)
    for dx, dy, b, al in (((0, 1.4, 1.5, .42), (0, 2.6, 4, .20)) if not lift else ((8 * lift, 26 * lift, 15 * lift, .42), (2, 6 * lift, 4, .28))):
        c.save(); c.translate(cx + dx, cy + dy); c.rotate(tilt); cast_shadow(c, k, r, 0, 0, b, al); c.restore()
    c.save(); c.translate(cx, cy); c.rotate(tilt); c.drawImageRect(body(k), r, LIN); c.restore()

def tinted(c, k, r, col, alpha=1.):
    c.drawImageRect(body(k), r, LIN, skia.Paint(AntiAlias=True, ColorFilter=skia.ColorFilters.Blend(T.rgba(col, alpha), skia.BlendMode.kSrcIn)))

def outline_of(k, w):
    """The die-cut edge as a path, centred, for cut lines."""
    a = body(k).toarray()[..., 3] > 128; b = skia.Region(); m = a[::3, ::3]; rects = []
    for y in range(m.shape[0]):
        d = np.flatnonzero(np.diff(np.r_[0, m[y].astype(int), 0]))
        for i in range(0, len(d), 2): rects.append(skia.IRect.MakeLTRB(int(d[i]), y, int(d[i + 1]), y + 1))
    b.setRects(rects); p = skia.Path(); b.getBoundaryPath(p); f = w / 200; p.transform(skia.Matrix().setScale(f, f).preTranslate(-150, -150)); sp = skia.Path()
    for i, v in enumerate(p_simplify(p)): (sp.moveTo if i == 0 else sp.lineTo)(*v)
    sp.close(); return sp

def p_simplify(p):
    pts = np.array([(q.x(), q.y()) for q in p.getPoints(p.countPoints())]); d = np.r_[0, np.cumsum(np.hypot(*np.diff(pts, axis=0).T))]; u = np.linspace(0, d[-1], 400, endpoint=False)
    x, y = np.interp(u, d, pts[:, 0]), np.interp(u, d, pts[:, 1]); return np.c_[ndimage.gaussian_filter1d(x, 3, mode='wrap'), ndimage.gaussian_filter1d(y, 3, mode='wrap')]

# ---------- the wall: 19 places stuck on by hand, each a bit off; upper ones overlap lower ones, so every name stays free ----------
WALL = [('mexico', 79, 285, -5), ('iceland', 162, 279, 4), ('portugal', 243, 286, -4), ('peru', 324, 279, 5),
        ('france', 81, 369, 5), ('costa_rica', 162, 364, -4), ('united_states', 243, 371, 4), ('morocco', 324, 364, -4),
        ('canada', 78, 454, -4), ('greece', 161, 448, 5), ('japan', 243, 454, -8), ('brazil', 325, 448, 4),
        ('spain', 81, 538, 5), ('united_kingdom', 160, 532, -4), ('bahamas', 245, 541, 4), ('germany', 325, 532, -4),
        ('italy', 106, 623, -5), ('colombia', 202, 619, 4), ('netherlands', 298, 623, -3)]
def wall(c, skip=(), w=85):
    for k, x, y, t in reversed(WALL):
        if k not in skip: stick(c, k, x, y, w, t)

# ---------- a marker hand, drawn for this one line ----------
G = {'r': [[(0, .5), (.03, 0)], [(.03, .28), (.14, .46), (.3, .47)]], 'o': [[(.24, .5), (.03, .36), (.05, .06), (.25, 0), (.42, .2), (.36, .45), (.2, .5)]],
     'd': [[(.36, .4), (.16, .5), (.01, .24), (.13, .01), (.34, .16), (.38, 1.0)], [(.37, .5), (.38, .1), (.47, 0)]], 'e': [[(.03, .24), (.36, .29), (.24, .51), (.04, .34), (.08, .05), (.27, -.01), (.42, .1)]],
     't': [[(.16, .85), (.14, .15), (.24, 0), (.36, .06)], [(0, .55), (.34, .59)]], 'a': [[(.36, .42), (.17, .5), (.01, .24), (.12, .0), (.32, .15), (.37, .48)], [(.37, .48), (.36, .1), (.46, .0)]],
     'm': [[(.0, .5), (.03, 0)], [(.03, .3), (.16, .5), (.26, .38), (.26, 0)], [(.26, .3), (.4, .5), (.51, .36), (.51, .06), (.59, 0)]], 'n': [[(.0, .5), (.03, 0)], [(.03, .3), (.19, .5), (.32, .36), (.32, .06), (.41, 0)]],
     'w': [[(0, .5), (.1, .02), (.23, .4), (.35, .0), (.5, .52)]], 'i': [[(.03, .5), (.04, .08), (.12, 0)], [(.05, .72), (.06, .74)]], 'c': [[(.36, .42), (.2, .51), (.02, .28), (.1, .02), (.38, .07)]],
     'h': [[(.02, 1.0), (.03, 0)], [(.03, .27), (.2, .5), (.33, .36), (.33, .06), (.42, 0)]], '2': [[(.02, .68), (.2, .88), (.38, .68), (.2, .3), (.0, .02)], [(.0, .02), (.44, .05)]],
     '8': [[(.36, .74), (.18, .88), (.05, .7), (.22, .48), (.38, .22), (.2, 0), (.02, .2), (.2, .46), (.36, .7)]], '!': [[(.05, .95), (.03, .28)], [(.03, .02), (.04, .03)]]}
def hand(c, words, x, y, em, col, wt=2.6, seed=3):
    rng = np.random.default_rng(seed); p = paint(col, stroke=wt)
    for ch in words:
        if ch == ' ': x += .3 * em; continue
        j = rng.normal(0, .018, 2) * em; w = 0
        for st in G[ch]:
            q = [(x + a * em, y + j[1] - b * em) for a, b in st]; w = max(w, max(a for a, _ in st)); path = skia.Path(); path.moveTo(*q[0])
            for i in range(len(q) - 1):                      # Catmull-Rom
                p0, p1, p2, p3 = q[max(i - 1, 0)], q[i], q[i + 1], q[min(i + 2, len(q) - 1)]
                path.cubicTo(p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6, p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, *p2)
            c.drawPath(path, p)
        x += (w + .13) * em
    return x

def big_count(s, n, base=218, size=68):
    f = font(size, 90, 800); w = put(s, str(n), L - 2, base, f, INK); g = font(27, 112.5, 800); put(s, 'countries', L + w + 9, base, g, INK, hang=.5)
    return w

def pill(s, x, y, w, h, words, fill=None, col=WHITE, size=16):
    if fill is None: dark_glass(s, x, y, w, h); s.changed()
    else: s.c.drawPath(rrect(x, y, w, h, h / 2, ), paint(fill))
    put(s, words, x + w / 2, y + h / 2 + size * CAP / 2, font(size, 102, 700), col, 'c')

def end(s, name, dark=False):
    s.changed(); status_bar(s); home_indicator(s, dark); print(s.save(OUT + name)); print('smallest', sorted({(round(z, 1), t) for t, _, z in WORDS})[:3], dict.fromkeys(P.RATIO))
