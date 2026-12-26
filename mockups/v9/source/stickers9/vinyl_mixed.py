"""Real vinyl set, group "mixed": Colombia, Brazil, Morocco, Iceland.

Same construction as style_b (one ink weight, flat fills, lettering plate, computed vinyl): only the art is new.
draw(canvas, country, cx, cy, size) is style_b.draw with these four registered.
"""
import math, os, sys
import numpy as np
import skia
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import style_b as B
from style_b import (poly, circ, rrect, union, tr, fill, line, shape, lettering, INK, CREAM, RED, RED_D, YEL, YEL_D,
                     PINK, PINK_D, BLUE, BLUE_D, TEAL, TEAL_D, SNOW_D, W)

from vinyl_europe_central import lettering as _eased          # the same letters with the weight eased, for a long name

COUNTRIES = ['colombia', 'brazil', 'morocco', 'iceland']
OUT = '/home/user/v2/out/v9/v3/vinyl'

CORAL, ORANGE = 0xFF6A5A, 0xFF9A3D
GREEN, GREEN_D, LIME = 0x34C97A, 0x17905F, 0x9CCB57
VIOLET, VIOLET_D = 0x9B8CFF, 0x7463E0
MINT, SKY = 0x8FE0C2, 0x8CC8F5
BROWN, BROWN_D = 0x8A4B43, 0x5E2F33
SAND, SAND_D = 0xF7C98A, 0xE09A55
WHITE = 0xFFFFFF
NIGHT, NIGHT_D = 0x3A4A94, 0x2A3473
VIOLET_S = 0x4B3FA6
SHEEN = 0x4A4990    # the one light tone allowed on ink-black feathers


def spline(pts, closed=True):
    """style_b's spline with a softer tangent, so heads, domes and bellies read round instead of faceted."""
    return B.spline(pts, closed, 0.29)


def ell(x, y, rx, ry):
    p = skia.Path()
    p.addOval(skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry))
    return p


def curve(*pts):
    return spline(list(pts), False)


def cut(a, b):
    return skia.Op(a, b, skia.PathOp.kIntersect_PathOp)


def minus(a, b):
    return skia.Op(a, b, skia.PathOp.kDifference_PathOp)


def leaf(c, x, y, l, w, rot, col, col_d, veins=0):
    """Pointed leaf growing up from (x, y), shaded on one half, with a midrib."""
    p = B.spline([(0, 0, 1), (-w, -l * .42), (0, -l, 1), (w, -l * .42)])
    half = poly((0, 2), (0, -l - 2), (w * 1.6, -l - 2), (w * 1.6, 2))
    v = []
    for i in range(veins):
        yy = -l * (.26 + .2 * i)
        v += [(tr(curve((0, yy), (-w * .62, yy - l * .13)), x, y, rot), INK, 1.2),
              (tr(curve((0, yy), (w * .62, yy - l * .13)), x, y, rot), INK, 1.2)]
    shape(c, tr(p, x, y, rot), col, (tr(half, x, y, rot), col_d), (tr(curve((0, 0), (0, -l * .8)), x, y, rot), INK, 1.4), *v)


# ------------------------------------------------------------------ COLOMBIA
def colombia(c):
    # coffee hills
    h2 = spline([(40, 104, 1), (50, 66), (70, 47), (88, 50), (103, 68), (108, 104, 1)])
    rows = [(curve((56, 60 + d), (74, 53 + d), (92, 57 + d), (112, 74 + d)), GREEN_D, 2.4) for d in (6, 15, 24, 33)]
    shape(c, h2, GREEN, *rows)
    # coffee branch
    br = curve((30, 96), (17, 80), (12, 60), (15, 40), (25, 24))
    line(c, br, INK, 3 + W); line(c, br, BROWN, 2.2)
    leaf(c, 25, 27, 28, 9.5, 20, GREEN, GREEN_D, 2)
    leaf(c, 16, 43, 24, 9, -28, GREEN, GREEN_D, 2)
    leaf(c, 15, 71, 19, 8, -58, GREEN, GREEN_D, 1)
    for x, y, r in ((21, 47, 5.6), (10.5, 52, 5.6), (17.5, 57, 6.2), (9, 78, 5.8), (18, 81, 6), (11, 88, 5.6)):
        ch = circ(x, y, r)
        shape(c, ch, RED, (minus(ch, circ(x - 1.8, y - 1.8, r)), RED_D))
        fill(c, circ(x - 1.8, y - 2, 1.2), WHITE)
    # steam
    for dx, dy, q in ((1, 0, .70), (15, 1, .56)):
        st = spline([(43, 57, 1), (37, 46), (44, 35), (38, 24), (43, 11, 1), (45, 23), (53, 33), (47, 44), (51, 57, 1)])
        shape(c, tr(st, 43 * (1 - q) + dx, 57 * (1 - q) + dy, 0, q), SNOW_D)
    # saucer and cup
    shape(c, ell(54, 95, 36, 7.5), CREAM, (ell(54, 98, 36, 7.5), SAND))
    hd = curve((76, 65), (89, 61), (92, 72), (85, 82), (72, 84))
    line(c, hd, INK, 5.2 + W); line(c, hd, YEL_D, 5.2 - W)
    cup = spline([(28, 58, 1), (80, 58, 1), (79, 71), (74, 84), (65, 93), (54, 95.5), (43, 93), (34, 84), (29, 71)])
    sh = poly((67, 50), (90, 50), (90, 100), (60, 100))
    band = poly((20, 71), (90, 71), (90, 82), (20, 82))
    tri = [poly((x - 4.6, 82), (x, 73.4), (x + 4.6, 82)) for x in np.arange(26.4, 86, 9.2).tolist()]
    shape(c, cup, YEL, (sh, YEL_D), (band, BLUE), (cut(sh, band), BLUE_D), *[(t, CREAM) for t in tri],
          (curve((20, 71), (90, 71)), INK, 1.5), (curve((20, 82), (90, 82)), INK, 1.5))
    shape(c, ell(54, 58, 26, 7), CREAM, (ell(54, 59.6, 22, 5), BROWN), (ell(54, 62, 20, 4.4), BROWN_D))
    # hummingbird
    c.save(); c.translate(79, 24); c.scale(1.12, 1.12); c.translate(-82, -27)
    w = W / 1.12
    w2 = spline([(82, 26, 1), (79, 12), (85, 1), (92, -5, 1), (95, 6), (94, 18), (90, 28, 1)])
    shape(c, w2, SKY, (curve((86, 20), (88.6, 4)), INK, 1.3), (curve((90, 21), (93, 9)), INK, 1.3), w=w)
    tail = spline([(93, 43, 1), (101, 50), (109, 60, 1), (101, 59.5, 1), (99, 64, 1), (92, 56), (87, 46, 1)])
    shape(c, tail, BLUE, (curve((93, 47), (101, 59)), INK, 1.3), w=w)
    line(c, curve((68, 23.5), (62, 24), (55.5, 26.4)), INK, 2.9)
    body = spline([(66.5, 22), (69, 15.5), (76, 14.5), (81.5, 20), (90, 28), (96, 45, 1), (86, 47), (77, 40), (74, 31), (68.5, 28)])
    bel = spline([(66, 27, 1), (74, 26), (80, 31), (86, 42), (97, 46, 1), (84, 56, 1), (68, 42, 1)])
    thr = spline([(64, 23.6, 1), (73, 23.4), (79, 27), (80, 33), (73, 36), (66, 31)])
    shape(c, body, TEAL, (bel, CREAM), (thr, PINK_D), w=w)
    w1 = spline([(80, 30, 1), (86, 22), (99, 17), (112, 18, 1), (107, 28), (97, 35), (86, 37)])
    shape(c, w1, SKY, (curve((88, 30), (105, 22)), INK, 1.3), (curve((90, 33.6), (102, 29)), INK, 1.3), w=w)
    fill(c, circ(73, 20.6, 1.75), INK); fill(c, circ(72.5, 20, .6), WHITE)
    c.restore()
    _eased(c, 'COLOMBIA', 1.5, 110.5, lambda u: 105.5 - 3.5 * np.sin(np.pi * np.clip(u, 0, 1)), lambda u: 123 + 3 * np.sin(np.pi * np.clip(u, 0, 1)),
              CREAM, CORAL, wdth=78, gap=2.4, wght=820)


# ------------------------------------------------------------------ BRAZIL
def frond(c, x, y, l, rot, col, col_d, n=6):
    """Fan palm leaf: pointed fingers from one hub."""
    f = [tr(spline([(-1.2, 0, 1), (-l * .13, -l * .55), (0, -l * (1 - .012 * abs(a) * .28), 1), (l * .13, -l * .55), (1.2, 0, 1)]), x, y, rot + a)
         for a in np.linspace(-78, 78, n).tolist()]
    u = union(circ(x, y, l * .3), *f)
    shape(c, u, col, *[(tr(poly((0, 0), (0, -l * 1.1), (l * .2, -l * 1.1), (l * .2, 0)), x, y, rot + a), col_d) for a in np.linspace(-78, 78, n).tolist()])


def brazil(c):
    # cable
    cab = curve((4, 66), (21.5, 34.5), (48, 1))
    # Sugarloaf
    c.save(); c.translate(0, -9)
    loaf = spline([(18, 120, 1), (24, 78), (28, 48), (34, 24), (44, 9), (56, 8), (68, 22), (77, 44), (86, 66), (98, 120, 1)])
    sh = spline([(56, 2, 1), (58, 18), (66, 32), (63, 48), (72, 64), (70, 82), (78, 110, 1), (110, 110, 1), (90, 10, 1)])
    shape(c, loaf, VIOLET, (sh, VIOLET_D), (curve((42, 20), (37, 33), (35, 48)), 0xD3CBFF, 1.9), (curve((50, 24), (47, 34)), 0xD3CBFF, 1.7),
          (curve((68, 42), (74, 56)), VIOLET, 1.8))
    c.restore()
    line(c, cab, INK, 1.8)
    # Urca, the lower hill
    ur = union(circ(5, 71, 8.5), circ(15, 66.5, 9), circ(27, 68, 9.5), circ(37, 77, 9), circ(47, 84, 9), circ(58, 90, 9), poly((-1, 72), (30, 68), (62, 92), (74, 112), (2, 112)))
    shape(c, ur, GREEN, (tr(ur, 3, 12), GREEN_D))
    # cable car
    c.save(); c.translate(2.5, 10)
    line(c, curve((19, 34), (19, 24)), INK, 2.2)
    fill(c, circ(19, 24.6, 2.3), INK)
    car = rrect(7.5, 32, 23, 16.5, 4)
    shape(c, car, YEL, (poly((0, 42.5), (40, 42.5), (40, 60), (0, 60)), CORAL))
    for x in (10.6, 20):
        shape(c, rrect(x, 35, 7.4, 6.6, 1.2), SKY, w=1.5)
    c.restore()
    # leaves
    frond(c, 17, 100, 27, -8, GREEN, GREEN_D)
    frond(c, 94, 92, 23, 34, GREEN, GREEN_D)
    # branch
    c.save(); c.translate(-1, -6)
    b = curve((42, 102), (66, 95), (112, 96))
    line(c, b, INK, 5 + W); line(c, b, BROWN, 5 - W)
    # toucan
    tail = spline([(88, 82, 1), (102, 80, 1), (106, 104), (103, 116, 1), (92, 116, 1)])
    shape(c, tail, INK)
    body = spline([(70, 48), (71, 37), (81, 31), (92, 35), (99, 48), (105, 66), (104, 86), (92, 97), (78, 93), (69, 80), (68, 64)])
    bib = spline([(66, 50, 1), (72, 44), (82, 45), (87, 54), (84, 66), (75, 72), (62, 70, 1)])
    ves = spline([(62, 66, 1), (76, 68), (86, 60, 1), (84, 70), (76, 76.5), (62, 74, 1)])
    shape(c, body, INK, (bib, CREAM), (ves, RED),
          (curve((96, 58), (99.5, 70), (97, 82)), SHEEN, 2.1), (curve((89, 66), (91.5, 75), (89, 84)), SHEEN, 2.1), (curve((84, 35), (90.5, 39)), SHEEN, 2.1))
    for x in (80, 88):
        for d in (-2.1, 2.1):
            line(c, curve((x + d, 92.5), (x + d, 98.4)), INK, 5)
        for d in (-2.1, 2.1):
            line(c, curve((x + d, 92.5), (x + d, 98.2)), SKY, 2)
    bk = spline([(73, 37.5, 1), (60, 33), (46, 36), (37, 47), (37.5, 57, 1), (46, 54), (60, 55), (72, 55.5, 1), (75, 47)])
    shape(c, bk, ORANGE, (poly((20, 49.5), (90, 47.5), (90, 60), (20, 60)), RED), (spline([(30, 40, 1), (45, 38, 1), (45.5, 47), (42, 58, 1), (30, 60, 1)]), INK),
          (curve((69, 41.6), (59, 38.5), (50, 40)), YEL, 2.4), (curve((36, 51), (52, 48.4), (76, 47.6)), INK, 1.6))
    shape(c, circ(80.5, 43.5, 4.6), SKY, w=1.6)
    fill(c, circ(80, 43.5, 2.5), INK); fill(c, circ(79.2, 42.6, .85), WHITE)
    c.restore()
    lettering(c, 'BRAZIL', 2, 110, lambda u: 102 - 4 * np.clip(u, 0, 1), lambda u: 127 - 2.5 * np.sin(np.pi * np.clip(u, 0, 1)) - 4 * u,
              YEL, GREEN, wdth=92, gap=2.5)


# ------------------------------------------------------------------ MOROCCO
def morocco(c):
    # low sun
    sn = circ(77, 33, 17)
    shape(c, sn, YEL, (minus(sn, circ(73, 29.5, 17.4)), YEL_D))
    # portal
    x0, x1, top = 1.5, 59.5, 13
    wall = poly((x0, top), (x1, top), (x1, 108), (x0, 108))
    mer = []
    for i in range(5):
        x = x0 + 1.2 + i * 11.6
        mer.append(poly((x, top + 2), (x, top - 6), (x + 2.4, top - 6), (x + 2.4, top - 11), (x + 6.8, top - 11), (x + 6.8, top - 6), (x + 9.2, top - 6), (x + 9.2, top + 2)))
    port = union(wall, *mer)
    shape(c, port, 0xF0713F, (poly((53, 0), (90, 0), (90, 110), (53, 110)), 0xCC4F33))
    # tile field round the arch
    tx0, tx1, ty = 7.5, 52.5, 19.5
    tile = poly((tx0, ty), (tx1, ty), (tx1, 110), (tx0, 110))
    st = []
    n = 4; s = (tx1 - tx0) / n
    for j in range(8):
        for i in range(n):
            x, y = tx0 + s * (i + .5), ty + s * (j + .5)
            r = s * .5
            st.append((poly((x, y - r), (x + r, y), (x, y + r), (x - r, y)), CREAM if (i + j) % 2 else YEL))
            st.append((poly((x, y - r * .42), (x + r * .42, y), (x, y + r * .42), (x - r * .42, y)), RED if (i + j) % 2 else BLUE_D))
    shape(c, tile, BLUE, *st)
    ax, ay, r = 30, 53, 16
    def arch(q):
        a = math.radians(32)
        rr = r + q
        p = skia.Path()
        p.moveTo(ax - rr * math.cos(a), 112); p.lineTo(ax - rr * math.cos(a), ay + rr * math.sin(a))
        p.arcTo(skia.Rect.MakeLTRB(ax - rr, ay - rr, ax + rr, ay + rr), 180 - 32, 180 + 64, False)
        p.lineTo(ax + rr * math.cos(a), 112); p.close()
        return p
    shape(c, arch(5.2), CREAM)
    door = arch(0)
    shape(c, door, CORAL, (poly((0, 30), (90, 30), (90, 48), (0, 48)), PINK_D), (poly((0, 72), (90, 72), (90, 90), (0, 90)), ORANGE),
          (spline([(5, 90, 1), (16, 84), (24, 79, 1), (34, 87), (60, 92, 1), (60, 112, 1), (5, 112, 1)]), YEL),
          (spline([(24, 79, 1), (23, 87), (29, 95), (26, 112, 1), (80, 112, 1), (60, 88, 1)]), YEL_D),
          (spline([(5, 90, 1), (16, 84), (24, 79, 1), (34, 87), (60, 92, 1), (60, 120, 1), (5, 120, 1)]), INK, 1.5))
    # dune
    du = spline([(2, 108, 1), (2, 98), (20, 95), (44, 97), (70, 93), (96, 92), (109, 97), (109, 108, 1)])
    shape(c, du, SAND, (tr(du, 0, 5.5), SAND_D))
    # lantern
    line(c, curve((30, 36), (30, 46)), INK, 1.9)
    c.save(); c.translate(30, -13)
    line(c, circ(0, 58.6, 2), INK, 1.9)
    shape(c, spline([(-8, 72, 1), (-6.5, 66.5), (0, 61, 1), (6.5, 66.5), (8, 72, 1)]), TEAL, (poly((2, 50), (12, 50), (12, 80), (2, 80)), TEAL_D))
    gl = spline([(-6.6, 73, 1), (6.6, 73, 1), (9.4, 83), (5.6, 94, 1), (-5.6, 94, 1), (-9.4, 83)])
    shape(c, gl, YEL, (spline([(0, 76, 1), (-4.2, 85), (0, 91), (4.2, 85)]), 0xFFE9A8), (curve((-3, 72), (-4.4, 83), (-2.6, 95)), INK, 1.4), (curve((3, 72), (4.4, 83), (2.6, 95)), INK, 1.4),
          (curve((-12, 83.4), (12, 83.4)), INK, 1.4))
    shape(c, rrect(-9, 70, 18, 4.4, 1.6), TEAL)
    shape(c, rrect(-7.6, 93, 15.2, 5, 1.6), TEAL_D)
    c.restore()
    # camel, drawn facing left and mirrored
    f = 0.93
    c.save(); c.translate(145, 104 * (1 - f)); c.scale(-f, f)
    w0 = W / f
    CA, CA_D = 0xF3B562, 0xD98A3E
    def leg(x, col, w=6.6):
        shape(c, poly((x, 74), (x + w, 74), (x + w * .82, 88), (x + w * .95, 104), (x + w * .05, 104), (x + w * .18, 88)), col, w=w0)
    leg(66, CA_D); leg(93, CA_D)
    leg(59, CA); leg(99, CA)
    tl = curve((105.5, 64), (110, 72), (108.4, 80))
    line(c, tl, INK, 2 + W); line(c, tl, CA, 1.8)
    fill(c, circ(108.2, 82, 3), INK)
    body = spline([(50, 43, 1), (57.5, 40, 1), (58, 50), (62, 59), (69, 57), (75, 45), (83, 39), (91, 45), (97, 56), (106, 62), (108, 72), (103, 82), (88, 82), (74, 82), (62, 80), (54, 72), (50, 58)])
    shape(c, body, CA, (spline([(46, 70, 1), (56, 71), (66, 77), (84, 77), (100, 74), (110, 62, 1), (112, 92, 1), (46, 92, 1)]), CA_D),
          (spline([(44, 40, 1), (54, 52), (56, 66), (48, 72, 1), (40, 60, 1)]), CA))
    # saddle cloth over the hump
    sad = spline([(70.5, 52, 1), (76, 43), (83, 37.4), (90, 43), (95.5, 52, 1), (97, 72, 1), (84, 74.5), (69.5, 72, 1)])
    shape(c, sad, RED, (poly((60, 59), (110, 59), (110, 67.4), (60, 67.4)), YEL), *[(poly((x, 59.8), (x + 3.2, 63.2), (x, 66.6), (x - 3.2, 63.2)), TEAL) for x in (73.4, 80, 86.6, 93.2)],
          (curve((60, 59), (110, 59)), INK, 1.4), (curve((60, 67.4), (110, 67.4)), INK, 1.4), (curve((66, 53.8), (100, 53.8)), PINK, 1.9))
    # head
    ear = spline([(55, 33, 1), (56, 26.5), (60.5, 24.5, 1), (61, 30), (58.5, 35, 1)])
    shape(c, ear, CA_D, w=w0)
    head = spline([(59, 32), (60.5, 40), (55, 46), (47, 46.5), (39, 48.5), (33.8, 45.6), (34.4, 39.6), (41, 36.4), (47, 31), (54, 28.6)])
    shape(c, head, CA, (spline([(30, 44, 1), (42, 44.5), (52, 41), (62, 40, 1), (62, 54, 1), (30, 54, 1)]), CA_D), w=w0)
    fill(c, spline([(47, 37), (49.4, 34.2), (52, 37), (49.6, 39.4)]), INK); fill(c, circ(50.2, 36, .8), WHITE)
    line(c, curve((35.6, 44), (39.6, 44.4), (43, 42.6)), INK, 1.4)
    fill(c, circ(36.8, 40.8, .95), INK)
    # halter
    line(c, curve((44, 34.4), (45, 40), (44, 46.8)), RED, 2)
    c.restore()
    lettering(c, 'MOROCCO', 2, 110, lambda u: 101 - 2.5 * np.sin(np.pi * np.clip(u, 0, 1)) + 2 * u, lambda u: 125 - 1 * np.sin(np.pi * np.clip(u, 0, 1)) + 2 * u,
              MINT, TEAL, wdth=72, gap=2.9)


# ------------------------------------------------------------------ ICELAND
def iceland(c):
    # night sky with the aurora folded across it
    sky = circ(65, 37, 41)
    a1 = spline([(10, 48, 1), (24, 26), (38, 18), (51, 25), (64, 32), (78, 22), (92, 9), (112, 4, 1), (112, 20, 1), (96, 27), (81, 39), (65, 48), (50, 42), (38, 36), (24, 46), (10, 66, 1)])
    a2 = spline([(28, 8, 1), (44, 2), (58, 8), (70, 6), (84, -6, 1), (92, 2, 1), (76, 14), (62, 17), (46, 11), (28, 18, 1)])
    ray = [(curve((x, y), (x + .8, y + l)), WHITE, 1.7) for x, y, l in ((33, 25.5, 8), (45, 25.5, 8), (57.5, 33, 7), (72, 31, 8), (85, 20.5, 9), (97, 12, 8))]
    shape(c, sky, VIOLET_S, (a2, VIOLET), (tr(a1, 0, 5), TEAL), (a1, MINT), (tr(a1, 0, 4.5), GREEN), (cut(a1, tr(a1, 0, 13)), GREEN), *ray,
          *[(circ(x, y, q), WHITE) for x, y, q in ((40, 7.5, 1.1), (98, 40, 1.2), (74, 1.5, 1.1), (100, 32.5, .8))])
    # peak
    pk = spline([(24, 108, 1), (38, 78), (52, 52), (62, 34, 1), (68, 30.5, 1), (76, 41), (88, 58), (100, 74), (111, 92, 1), (111, 108, 1)])
    sh = spline([(68, 26, 1), (67, 44), (73, 58), (70, 74), (76, 110, 1), (130, 110, 1), (100, 30, 1)])
    snow = spline([(56, 26, 1), (80, 26, 1), (92, 61, 1), (86, 60), (83, 55, 1), (80, 62), (76.5, 65), (73, 56, 1), (69, 64), (65, 69), (61.5, 58, 1), (57, 62), (46, 65, 1)])
    shape(c, pk, NIGHT, (sh, NIGHT_D), (snow, WHITE), (cut(snow, sh), SNOW_D), (snow, INK, W * .85))
    # waterfall between two basalt shoulders
    fall = spline([(74, 74, 1), (81, 71.5), (92, 74, 1), (93, 88), (97, 104, 1), (69, 104, 1), (73, 88)])
    shape(c, fall, SKY, (curve((79, 74), (78.6, 88), (76, 104)), WHITE, 2.6), (curve((86, 74), (86.6, 90), (89, 104)), WHITE, 2.6), (curve((82.6, 78), (82.6, 90)), WHITE, 1.7))
    def rock(p, *t):
        shape(c, p, GREEN, *t)
    rr = spline([(90.5, 74, 1), (99, 70), (108, 73), (112, 82), (112, 108, 1), (96, 108, 1), (93, 88)])
    shape(c, rr, GREEN, (tr(rr, 0, 7), NIGHT), (tr(rr, 0, 7), INK, 1.5), (curve((100, 82), (101, 92)), 0x6B7AC4, 1.7), (curve((106, 84), (107, 90)), 0x6B7AC4, 1.7))
    rl = spline([(48, 108, 1), (52, 84), (60, 73), (70, 71), (75.5, 74, 1), (73.5, 90), (71, 108, 1)])
    shape(c, rl, GREEN, (tr(rl, 0, 7), NIGHT), (tr(rl, 0, 7), INK, 1.5), (curve((62, 84), (61, 93)), 0x6B7AC4, 1.7), (curve((68, 82), (67.4, 88)), 0x6B7AC4, 1.7))
    mist = union(circ(70, 99, 5), circ(77, 97, 5.4), circ(85, 98, 5.8), circ(94, 99, 5.2), rrect(66, 99, 33, 8, 3))
    shape(c, mist, WHITE)
    # puffin on its rock
    c.save(); c.translate(1, -4.5)
    rk = spline([(0, 112, 1), (0, 95), (14, 92), (34, 91), (50, 95), (54, 112, 1)])
    shape(c, rk, GREEN, (tr(rk, 0, 5.5), NIGHT))
    for x in (17, 30):
        ft = spline([(x - 2, 87, 1), (x + 2.4, 87, 1), (x + 3, 91), (x + 9.5, 95.6, 1), (x + 3, 96.6), (x - 4, 96, 1), (x - 1.6, 92)])
        shape(c, ft, ORANGE)
    body = spline([(26, 29), (36, 33), (40, 43), (39, 53), (44, 65), (43, 80), (33, 91), (17, 91), (2, 97, 1), (6, 82), (7, 66), (12, 52), (13, 38)])
    belly = spline([(48, 60.5, 1), (36, 62), (27, 60.5), (21, 66), (20, 80), (28, 94, 1), (52, 94, 1), (54, 60, 1)])
    bsh = spline([(50, 62, 1), (39, 78), (26, 86), (18, 82, 1), (24, 100, 1), (56, 96, 1)])
    face = spline([(42, 36, 1), (33, 33.6), (23, 36.6), (18.6, 44), (22.5, 51.6), (32, 54.6), (43, 54, 1)])
    shape(c, body, INK, (belly, WHITE), (cut(bsh, belly), SNOW_D), (face, WHITE), (minus(face, tr(face, 1.2, -3.6)), SNOW_D))
    wing = spline([(11, 60, 1), (19, 60), (23.5, 70), (20, 82), (8, 92, 1), (7, 76)])
    fill(c, wing, INK)
    line(c, curve((13.4, 65), (12.4, 76), (10.6, 84)), SHEEN, 2.1); line(c, curve((18, 66), (18, 74), (15.8, 81)), SHEEN, 2.1)
    line(c, curve((19.6, 34.4), (26, 32.2)), SHEEN, 2.1)
    bk = spline([(37, 37, 1), (45, 38), (53, 44), (57, 53, 1), (47, 55.5), (38, 56, 1), (36, 47)])
    shape(c, bk, RED, (spline([(30, 30, 1), (42.6, 30, 1), (44.4, 46), (43, 60, 1), (30, 60, 1)]), BLUE), (curve((42.8, 34), (44.6, 46), (43, 58)), YEL, 2.8),
          (curve((49.8, 36), (51.2, 46), (49.6, 58)), YEL, 1.9), (curve((43, 48.6), (57, 52.4)), INK, 1.4))
    fill(c, circ(37.8, 54.2, 2.2), YEL_D)
    fill(c, circ(29.4, 43.4, 3.0), INK); fill(c, circ(28.4, 42.2, 1.05), WHITE)
    line(c, curve((26.0, 39.4), (29.2, 37.6), (32.4, 39.0)), INK, 1.5)
    line(c, curve((26.6, 44.2), (23, 46)), INK, 1.4)
    c.restore()
    lettering(c, 'ICELAND', 3, 109, lambda u: 100 + 2 * np.sin(np.pi * np.clip(u, 0, 1)), lambda u: 125 + 3 * np.sin(np.pi * np.clip(u, 0, 1)),
              0xDCD6FF, VIOLET, wdth=88, gap=2.5)


B.ART.update(colombia=(colombia, 1.5), brazil=(brazil, -1.5), morocco=(morocco, -1.2), iceland=(iceland, -2.0))


def draw(canvas, country, cx, cy, size):
    B.draw(canvas, country, cx, cy, size)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    pos = [(110, 92), (292, 92), (110, 268), (292, 268)]
    B._page(1206, 1080, 3, [(k, *p, 112) for k, p in zip(COUNTRIES, pos)], f'{OUT}/proof-mixed.png')
    b = B._bounds('iceland')
    B._page(900, 900, 6, [('iceland', 75, 74, 114)], f'{OUT}/large-iceland.png')
    for k in COUNTRIES:
        b = B._bounds(k); print(k, 'height at 112 wide: %.1f  art width %.1f' % (112 * (b[3] - b[2]) / (b[1] - b[0]), b[1] - b[0]))
    for k in ('japan', 'mexico', 'peru'):
        b = B._bounds(k); print('  ref', k, '%.1f  %.1f' % (112 * (b[3] - b[2]) / (b[1] - b[0]), b[1] - b[0]))
