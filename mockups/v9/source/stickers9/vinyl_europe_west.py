"""Real vinyl stickers, group europe_west. Same construction as style_b.py (its helpers, ink weight, lettering, vinyl)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import skia
import style_b as B
from style_b import (spline, poly, circ, rrect, union, tr, fill, line, shape, lettering,
                     INK, CREAM, RED, RED_D, YEL, YEL_D, PINK, PINK_D, BLUE, BLUE_D, TEAL, TEAL_D, SNOW_D, W)

COUNTRIES = ['united_kingdom', 'france', 'spain', 'portugal']
OUT = '/home/user/v2/out/v9/v3/vinyl'
WHITE = 0xFFFFFF
VIO, VIO_L, VIO_D = 0x9B8CFF, 0xC9BFFF, 0x6F5DDB
WOOD = 0x8A4B43
GREEN, GREEN_L, GREEN_D = 0x2FB574, 0x7FE0A0, 0x1C8A62


def seg(*pts):
    return spline(list(pts), False)


def arc(y, a):
    return lambda u: y - a * np.sin(np.pi * np.clip(u, 0, 1))


def smooth_loop(half):
    """A symmetric closed curve with even curvature, from its right half (top to bottom)."""
    from scipy.interpolate import splprep, splev
    pts = list(half) + [(-x, y) for x, y in half[-2:0:-1]] + [half[0]]
    tck, _ = splprep(np.array(pts, float).T, s=0, per=True)
    x, y = splev(np.linspace(0, 1, 240, endpoint=False), tck)
    return poly(*[(float(a), float(b)) for a, b in zip(x, y)])


def inter(a, b):
    return skia.Op(a, b, skia.PathOp.kIntersect_PathOp)


def minus(a, b):
    return skia.Op(a, b, skia.PathOp.kDifference_PathOp)


# ------------------------------------------------------------------ UNITED KINGDOM
def united_kingdom(c):
    """Second pass (v9): the bus is the hero, the clock tower and a cloud stand behind it."""
    GL = 0xBFE3F7
    cl = union(rrect(6, 24, 46, 12, 6), circ(20, 22, 9), circ(33, 17.5, 11), circ(44.5, 25, 7.4)); shape(c, cl, WHITE, (rrect(0, 29.6, 70, 12, 0), SNOW_D))
    x = 77; c.save(); c.translate(0, -.6)
    line(c, seg((x, -8), (x, -13.5)), INK, 3.2)
    shape(c, poly((x - 13, 15), (x - 8, 3), (x - 3.8, .5), (x, -10), (x + 3.8, .5), (x + 8, 3), (x + 13, 15)), TEAL, (poly((x + 1.7, -13), (x + 22, -13), (x + 22, 22), (x + 4.6, 22)), TEAL_D))
    shape(c, poly((x - 11.5, 40), (x + 11.5, 40), (x + 11.5, 84), (x - 11.5, 84)), YEL, (poly((x + 4, 30), (x + 22, 30), (x + 22, 110), (x + 4, 110)), YEL_D), (seg((x - 4, 44), (x - 4, 110)), INK, 1.5), (seg((x + 4, 44), (x + 4, 110)), INK, 1.5))
    shape(c, rrect(x - 15, 15, 30, 29, 1.6), YEL, (poly((x + 8.4, 0), (x + 24, 0), (x + 24, 60), (x + 8.4, 60)), YEL_D))
    shape(c, circ(x, 29.4, 10.8), WHITE); line(c, seg((x, 29.4), (x, 22)), INK, 2.1); line(c, seg((x, 29.4), (x + 5, 32.2)), INK, 2.1)
    shape(c, rrect(x - 17, 42, 34, 5.4, 1.3), CREAM); shape(c, rrect(x - 16, 12.4, 32, 5, 1.3), CREAM)
    c.restore()
    # the bus, side on, nose to the left: long roof, short bonnet, an open platform at the back
    c.save(); c.translate(0, -2.5)
    deck = skia.Path(); deck.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(12, 40, 101, 88), 1, 1)); rr = skia.RRect(); rr.setRectRadii(skia.Rect.MakeLTRB(12, 40, 101, 88), [skia.Point(6, 6), skia.Point(10, 10), skia.Point(3.5, 3.5), skia.Point(2, 2)]); deck = skia.Path(); deck.addRRect(rr)
    rr = skia.RRect(); rr.setRectRadii(skia.Rect.MakeLTRB(4, 68, 30, 88), [skia.Point(5, 5), skia.Point(0, 0), skia.Point(0, 0), skia.Point(3, 3)]); nose = skia.Path(); nose.addRRect(rr); body = union(deck, nose)
    shape(c, body, RED, (rrect(0, 80.5, 120, 20, 0), RED_D), (rrect(10, 59.6, 100, 4.6, 0), CREAM), (rrect(84, 64.2, 20, 18.5, 0), 0x7C1F2B), (seg((19, 43.4), (90, 43.4)), 0xFF8A70, 1.8), (seg((9, 71.6), (13, 71.6)), 0xFF8A70, 1.8))
    line(c, seg((84.2, 64), (84.2, 82.6)), INK, 1.8); line(c, seg((93.6, 64.4), (93.6, 82.4)), INK, 3.4); line(c, seg((93.6, 64.4), (93.6, 82.2)), CREAM, 1.3); line(c, seg((84, 82.7), (101, 82.7)), INK, 1.8)
    for i in range(5): shape(c, rrect(17 + i * 16, 46.6, 12.6, 9.8, 1.8), GL, (poly((17 + i * 16, 56.4), (25 + i * 16, 46.6), (30 + i * 16, 46.6), (22 + i * 16, 56.4)), WHITE), w=1.8)
    shape(c, B.spline([(16.4, 67, 1), (28.6, 67, 1), (28.6, 77.4, 1), (16.4, 77.4, 1)]), GL, w=1.8)
    for i in range(3): shape(c, rrect(33 + i * 16.4, 67, 13, 10.4, 1.8), GL, (poly((33 + i * 16.4, 77.4), (41 + i * 16.4, 67), (46 + i * 16.4, 67), (38 + i * 16.4, 77.4)), WHITE), w=1.8)
    shape(c, circ(6.4, 76.6, 3), YEL, w=1.8)
    for wx in (23.5, 73):
        g = circ(wx, 88, 10.6); c.save(); c.clipPath(body, skia.ClipOp.kIntersect, True); fill(c, g, INK); c.restore()
        shape(c, circ(wx, 88, 8), 0x4A4870); shape(c, circ(wx, 88, 3.4), CREAM, w=1.6)
    c.restore()
    A, A_D = 0xB5DCFF, 0x6FB1F5
    lettering(c, 'UNITED', 8, 104, arc(94, 3.4), arc(111, 3.4), A, A_D, wdth=104, gap=2.4)
    lettering(c, 'KINGDOM', 1, 111, arc(116, 4.0), arc(135.5, 4.0), A, A_D, wdth=86, gap=2.3)


# ------------------------------------------------------------------ FRANCE
def croissant(c, x, y, rot, s):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    w = W / s
    D, DD, L = 0xF59A3A, 0xD9702A, 0xFFCB73
    R = [(8.6, -15.6, 1), (16.4, -14.2), (20.2, -5.2, 1), (25.6, -1.6), (27.4, 6.4), (24.4, 13.6), (20.4, 11.4), (15.6, 6.4), (9, 3.4)]
    crescent = spline([(0, -17.8)] + R + [(0, 2.6)] + [(-q[0], *q[1:]) for q in R[::-1]])
    low = tr(crescent, 0, 6.6)
    ink, light = [], [(seg((-4.6, -13.4), (0, -14.2), (3.4, -13.7)), L, 2.2)]
    for q in (-1, 1):
        ink += [(seg((q * 8.6, -15.6), (q * 10.2, -6), (q * 7.4, 4)), INK, w * .85), (seg((q * 20.2, -5.2), (q * 18.6, 1.6), (q * 14.2, 7)), INK, w * .85)]
        light += [(seg((q * 13, -10.8), (q * 15.2, -9.4), (q * 16.2, -7.2)), L, 2.2), (seg((q * 22.8, 1.4), (q * 23.8, 4)), L, 2.2)]
    core = inter(crescent, spline([(-40, 14, 1), (-22, 4.5), (-15.4, -1), (0, -5), (15.4, -1), (22, 4.5), (40, 14, 1), (40, 40, 1), (-40, 40, 1)]))
    shape(c, crescent, D, (core, DD), *light, *ink, w=w)
    c.restore()


def lavender(c, x0, y0, bend, top, n, s=1.0):
    """A sprig from (x0, y0) up to top=(x, y), whorls of buds, widest low."""
    xt, yt = top
    st = seg((x0, y0), (x0 + bend, (y0 + yt) / 2), (xt, yt + 4))
    line(c, st, INK, 2.2 + W); line(c, st, GREEN, 2.1)
    dx, dy = xt - (x0 + bend), yt - (y0 + yt) / 2
    ang = math.degrees(math.atan2(dx, -dy))
    bud = spline([(0, 4.2, 1), (-3.8, -.4), (0, -5.6), (3.8, -.4)])
    sn, cs = math.sin(math.radians(ang)), math.cos(math.radians(ang))
    parts = []
    for i in range(n):
        d = i * 7.4 * s
        k = s * (0.92 + 0.10 * i)
        for q, col in ((-1, VIO), (1, VIO_D)):
            parts.append((tr(tr(tr(bud, 0, 0, q * 42, k), q * 3.7 * k, 0), xt - sn * d, yt + cs * d, ang), col))
    parts = [(tr(bud, xt + sn * 5.4 * s, yt - cs * 5.4 * s, ang, 1.05 * s), VIO_L)] + parts
    for b, col in parts:
        line(c, b, INK, W * 1.5)
    for b, col in parts[::-1]:
        shape(c, b, col, w=1.3)


def france(c):
    # evening sun
    sun = circ(70, 33, 25)
    shape(c, sun, PINK, (minus(sun, circ(64, 28, 26)), PINK_D))
    # tower
    x = 56
    T, T_D = BLUE, BLUE_D
    line(c, seg((x, 0), (x, -11)), INK, 3.2)
    def side(q):
        return [(x + q * 2.3, 2, 1), (x + q * 4.0, 26), (x + q * 7.6, 45), (x + q * 14.6, 68), (x + q * 29, 101, 1)]
    out = spline(side(-1) + side(1)[::-1])
    arch = spline([(x - 15.5, 110, 1), (x - 13.2, 96), (x, 80), (x + 13.2, 96), (x + 15.5, 110, 1)])
    gap2 = spline([(x - 6.6, 67, 1), (x - 3.2, 55), (x, 50, 1), (x + 3.2, 55), (x + 6.6, 67, 1)])
    body = minus(minus(out, arch), gap2)
    lat = []
    for a, b, wa, wb in ((8, 20, 3, 3.8), (20, 32, 3.8, 5.2), (32, 45, 5.2, 7.8)):
        lat += [(seg((x - wa, a), (x + wb, b)), INK, 1.4), (seg((x + wa, a), (x - wb, b)), INK, 1.4)]
    for q in (-1, 1):
        lat += [(seg((x + q * 3.6, 53), (x + q * 13, 63)), INK, 1.4), (seg((x + q * 8.8, 49), (x + q * 6.8, 66)), INK, 1.4),
                (seg((x + q * 12, 84), (x + q * 25, 91)), INK, 1.4), (seg((x + q * 20.5, 79), (x + q * 14, 97)), INK, 1.4),
                (seg((x + q * 17, 92), (x + q * 28, 104)), INK, 1.4)]
    shade = poly((x + 1, -5), (x + 60, -5), (x + 60, 120), (x + 1, 120))
    shape(c, body, T, (shade, T_D), *lat)
    for y, hw, h in ((67, 18.5, 6.4), (43.5, 10.5, 5.2), (1, 5, 5)):
        shape(c, rrect(x - hw, y, hw * 2, h, 1.2), 0x7FB0FF, (poly((x + hw * .3, y - 1), (x + 40, y - 1), (x + 40, y + 9), (x + hw * .3, y + 9)), T))
    # lavender
    lavender(c, 26, 100, 0, (25, 32), 5, 1.0)
    lavender(c, 20, 100, -5, (8.5, 53), 4, .95)
    croissant(c, 85, 86, 11, 1.03)
    lettering(c, 'FRANCE', 2, 110, arc(101, 4), lambda u: 125 + 1.5 * np.sin(np.pi * np.clip(u, 0, 1)), VIO_L, VIO, wdth=92, gap=2.5)


# ------------------------------------------------------------------ SPAIN
def leaf(c, x, y, rot, l, w, col=GREEN, dark=GREEN_D):
    p = spline([(0, 0, 1), (-w, -l * .5), (0, -l, 1), (w, -l * .5)])
    shape(c, tr(p, x, y, rot), col, (tr(poly((0, 2), (0, -l - 2), (w * 2, -l), (w * 2, 2)), x, y, rot), dark))


def spain(c):
    # fan
    fx, fy, R, A0, A1, n = 56, 93, 59, -78, 78, 11
    def P(a, r):
        a = math.radians(a); return fx + math.sin(a) * r, fy - math.cos(a) * r
    st = (A1 - A0) / n
    def wedge(i, r0, r1, bulge=0.0):
        a, b = A0 + i * st, A0 + (i + 1) * st
        p = skia.Path(); p.moveTo(*P(a, r0)); p.lineTo(*P(a, r1))
        p.quadTo(*P((a + b) / 2, r1 + bulge), *P(b, r1)); p.lineTo(*P(b, r0)); p.close()
        return p
    for i in range(n):
        shape(c, wedge(i, 0, 36), CREAM, w=1.5)
    cloth = union(*[wedge(i, 31, R, 9) for i in range(n)])
    inn = []
    for i in range(n):
        if i % 2:
            inn.append((wedge(i, 20, R + 10), RED_D))
        inn.append((minus(wedge(i, 20, R + 10, 9), wedge(i, 20, R - 6, 9)), PINK if i % 2 == 0 else PINK_D))
        inn.append((circ(*P(A0 + (i + .5) * st, 44), 2.7), YEL))
    inn += [(seg(P(A0 + i * st, 20), P(A0 + i * st, R + 4)), INK, 1.5) for i in range(1, n)]
    shape(c, cloth, RED, *inn)
    # guitar
    c.save(); c.translate(57, 74); c.rotate(17)
    G, G_D = 0xF9BE66, 0xDD8A3C
    shape(c, spline([(-5, -66, 1), (-6, -80, 1), (0, -82), (6, -80, 1), (5, -66, 1)]), WOOD)
    for y in (-77, -71.5):
        for q in (-1, 1):
            shape(c, circ(q * 8, y, 1.7), CREAM, w=1.6)
    body = smooth_loop([(0, -27), (8.5, -26), (14.2, -19.5), (13.2, -11), (12.6, -5), (17.6, 2), (20.8, 12), (16.5, 23), (6.5, 28), (0, 28.4)])
    shape(c, body, G, (minus(body, tr(body, -5, -3)), G_D))
    shape(c, circ(0, -5.5, 7.2), INK, w=1)
    line(c, circ(0, -5.5, 8.4), CREAM, 1.3)
    shape(c, poly((-3.6, -67), (3.6, -67), (3.6, -10), (-3.6, -10)), 0xB5654C)
    for y in np.arange(-60, -14, 7.6).tolist():
        line(c, seg((-3, y), (3, y)), INK, 1.4)
    shape(c, rrect(-9, 10.5, 18, 4.6, 1.2), WOOD, w=1.7)
    for q in (-1.5, 1.5):
        line(c, seg((q, -66), (q, 11)), CREAM, .95)
    c.restore()
    # oranges
    O, O_D = 0xFF8E2E, 0xEA6A22
    leaf(c, 24, 77, 20, 19, 5.4)
    for ox, oy, r in ((29, 91, 10.5), (13, 85, 12.8)):
        o = circ(ox, oy, r)
        shape(c, o, O, (minus(o, circ(ox - 3.4, oy - 3, r + .4)), O_D), (seg((ox - r * .62, oy - r * .1), (ox - r * .42, oy - r * .5), (ox - r * .1, oy - r * .66)), 0xFFD08A, 1.8))
    leaf(c, 14, 74.5, -58, 16, 4.8)
    leaf(c, 14, 74.5, 28, 17, 5)
    # cut orange
    hx, hy, r = 97, 89, 13
    shape(c, circ(hx, hy, r), O)
    fill(c, circ(hx, hy, r - 2.7), CREAM)
    for i in range(8):
        w = spline([(0, -1.6, 1), (-2.7, -7.6), (-2.3, -9.7), (0, -10.3), (2.3, -9.7), (2.7, -7.6)])
        fill(c, tr(w, hx, hy, 45 * i + 10, .9), O)
    lettering(c, 'SPAIN', 4, 108, lambda u: 100 - 3.5 * np.sin(np.pi * np.clip(u, 0, 1)), lambda u: 126 + 3 * np.sin(np.pi * np.clip(u, 0, 1)),
              YEL, RED, wdth=100, gap=2.8)


# ------------------------------------------------------------------ PORTUGAL
def tile(c, x, y, s):
    """One azulejo: corner rounds, a four-petal flower, a yellow eye."""
    sq = rrect(x, y, s, s, 0)
    h = s / 2
    pet = spline([(0, 0, 1), (-s * .15, -s * .20), (0, -s * .40, 1), (s * .15, -s * .20)])
    shape(c, sq, WHITE, *[(circ(x + a * s, y + b * s, s * .27), BLUE) for a in (0, 1) for b in (0, 1)],
          *[(circ(x + a * s, y + b * s, s * .115), SNOW_D) for a in (0, 1) for b in (0, 1)],
          *[(tr(pet, x + h, y + h, a), BLUE_D) for a in (0, 90, 180, 270)], (circ(x + h, y + h, s * .095), YEL), w=1.6)


def sardine(c, x, y, rot, s=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    F, F_D, BK = 0xBFE0F2, 0x86BBDD, TEAL
    tail = spline([(17, 0, 1), (23, -4), (30, -9, 1), (27.6, 0), (30, 9, 1), (23, 4)])
    shape(c, tail, BK)
    shape(c, spline([(-3, -6, 1), (1, -12.6), (8, -11.4, 1), (7, -5, 1)]), BK)
    body = spline([(-25, 1.4), (-17, -6.2), (-3, -8.8), (10, -5.6), (20, -1.8, 1), (20, 1.8, 1), (10, 6), (-3, 8.4), (-17, 6.6)])
    shape(c, body, F, (spline([(-30, -12, 1), (30, -12, 1), (24, 0, 1), (8, -2), (-6, -2.6), (-14, -2), (-30, -1, 1)]), BK),
          (spline([(-30, 6, 1), (-10, 4.6), (22, .6, 1), (22, 14, 1), (-30, 14, 1)]), F_D),
          (seg((-12.4, -9), (-10, 0), (-13, 9)), INK, 1.6))
    for q in (-3.5, 2.5, 8.5):
        fill(c, circ(q, 1.0 - q * .05, 1.35), INK)
    fill(c, circ(-17.4, -.6, 2.3), INK); fill(c, circ(-18, -1.3, .8), WHITE)
    c.restore()


def portugal(c):
    # tile wall
    c.save(); c.translate(36, 46); c.rotate(-7)
    s = 23
    wall = rrect(-1.5 * s, -1.5 * s, 3 * s, 3 * s, 1)
    fill(c, wall, INK)
    for i in range(3):
        for j in range(3):
            tile(c, (i - 1.5) * s, (j - 1.5) * s, s)
    line(c, rrect(-1.5 * s, -1.5 * s, 3 * s, 3 * s, 1), INK, W)
    c.restore()
    # tram: front on the left, side running back to the right
    xl, xr, xb = 35, 72, 108
    def S(u, v):                              # side plane
        x = xr + (xb - xr) * u
        a, b = 21 + 9 * u, 93 - 6 * u
        return x, a + (b - a) * v
    def quad(u0, v0, u1, v1):
        return poly(S(u0, v0), S(u1, v0), S(u1, v1), S(u0, v1))
    GL = 0xBFE3F7
    # pole
    line(c, seg((85, 19), (105, -2)), INK, 3.0)
    for u in (.30, .74):
        x, y = S(u, 1)
        shape(c, circ(x, y + .4, 5.8 - u), 0x4A4870)
        fill(c, circ(x, y + 1.6, 1.8), CREAM)
    # side
    shape(c, quad(0, 0, 1, 1), YEL_D, (quad(-.1, -.1, 1.1, .50), 0xF3DDB4), (quad(-.1, .84, 1.1, 1.1), RED_D),
          (seg(S(0, .50), S(1, .50)), INK, 1.6), (seg(S(0, .84), S(1, .84)), INK, 1.6))
    for u in (.09, .39, .69):
        shape(c, quad(u, .13, u + .23, .43), GL, w=1.7)
    line(c, seg(S(.1, .67), S(.9, .67)), YEL, 1.7)
    # front
    fr = poly((xl, 21), (xr, 21), (xr, 93), (xr - 3, 97), (xl + 3, 97), (xl, 93))
    shape(c, fr, YEL, (rrect(0, 0, 100, 57, 0), CREAM), (rrect(0, 81, 100, 20, 0), RED),
          (seg((0, 57), (100, 57)), INK, 1.6), (seg((0, 81), (100, 81)), INK, 1.6))
    m = (xl + xr) / 2
    shape(c, rrect(m - 8.2, 29, 16.4, 23, 1.6), GL, (poly((m - 9, 47), (m + 9, 33), (m + 9, 39), (m - 9, 53)), WHITE), w=1.8)
    for x0 in (xl + 3.4, xr - 9.2):
        shape(c, rrect(x0, 31, 5.8, 20, 1.4), GL, w=1.8)
    shape(c, circ(m, 68.5, 6.6), CREAM)
    fill(c, circ(m, 68.5, 3.4), WHITE)
    # roof
    rf = spline([(xl - 3.4, 23, 1), (xl + 1.5, 13.4, 1), (xr - 2, 13, 1), (xb + 1, 23.6, 1), (xb + 3, 31, 1), (xr + 1, 23, 1)])
    shape(c, rf, YEL_D, (poly((xr - 1, 10), (xb + 9, 20), (xb + 9, 40), (xr + 1, 28)), 0xD97A1E))
    sign = rrect(m - 11, 7.4, 22, 11.6, 1.8)
    shape(c, sign, INK)
    fill(c, rrect(m - 9, 9.2, 18, 8, .8), CREAM)
    for ch, dx in (('2', -5.2), ('8', .7)):
        digit(c, ch, m + dx, 15.9, 5.4)
    sardine(c, 20, 86.5, -13, .92)
    bt = arc(122.5, 4)                         # ink under the bowl of the P, so the plate has no notch
    us = np.linspace(.012, .1, 12)
    fill(c, poly((3, 108), (12.4, 106), *[(float(1.5 + 109 * u), float(bt(u) + 4.3)) for u in us[::-1]]), INK)
    lettering(c, 'PORTUGAL', 1.5, 110.5, arc(101, 4), arc(122.5, 4), GREEN_L, GREEN, wdth=74, gap=2.1)


def digit(c, ch, x, y, h):
    g = B.glyphs(ch, 100)[0]
    lo, hi = min(q[:, 1].min() for q in g), max(q[:, 1].max() for q in g)
    p, a, k = skia.Path(), min(q[:, 0].min() for q in g), h / (hi - lo)
    for q in g:
        p.addPoly([skia.Point(float(x + (i - a) * k), float(y - (j - lo) * k)) for i, j in q], True)
    fill(c, p, INK)


# registered under this group's own keys, so style_b's renderer (cut, laminate, shadow) is used as written
B.ART.update(united_kingdom=(united_kingdom, 1.2), france=(france, -1.8), spain=(spain, 1.5), portugal=(portugal, -1.5))


def draw(canvas, country, cx, cy, size):
    B.draw(canvas, country, cx, cy, size)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    at = [(110, 92), (292, 92), (110, 268), (292, 268)]
    B._page(1206, 1080, 3, [(k, *p, 112) for k, p in zip(COUNTRIES, at)], f'{OUT}/proof-europe_west.png')
    B._page(900, 900, 6, [('portugal', 75, 74, 114)], f'{OUT}/large-portugal.png')
    for k in COUNTRIES:
        b = B._bounds(k); print(k, 'height at 112 wide: %.1f' % (112 * (b[3] - b[2]) / (b[1] - b[0])))
