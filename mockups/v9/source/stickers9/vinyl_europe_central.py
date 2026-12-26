"""Real vinyl set, group europe_central: Italy, Netherlands, Germany, Greece.

Same construction as style_b (its paths, ink weight, lettering, cut, laminate and shadow are imported).
"""
import functools, math, os, sys
import numpy as np
import skia
sys.path.insert(0, '/home/user/v2/stickers9')
import style_b as B
from style_b import (INK, CREAM, RED, RED_D, YEL, YEL_D, PINK, PINK_D, BLUE, BLUE_D, TEAL, TEAL_D, SNOW_D, W,
                     poly, circ, rrect, union, tr, fill, line, shape)

COUNTRIES = ['italy', 'netherlands', 'germany', 'greece']
OUT = '/home/user/v2/out/v9/v3/vinyl'
GREEN, GREEN_D, LIME = 0x2FB56B, 0x1B8354, 0x9CCB57
WHITE = 0xFFFFFF
CREAM_D = 0xF0CFA0
BROWN = 0x8A4B43
SKY = 0x6DB6F2


def spline(pts, closed=True, t=0.27):
    """B.spline at a gentler tension, for rounder dough, leaves and hills."""
    return B.spline(pts, closed, t)


def arc_top(u):
    return np.sin(np.pi * np.clip(u, 0, 1))


_RAW = B.glyphs.__wrapped__


@functools.lru_cache(None)
def glyphs_at(text, wdth, wght):
    """B.glyphs with the weight eased, so narrow letters keep their counters in a long name."""
    from fontTools.varLib import instancer
    real = instancer.instantiateVariableFont
    instancer.instantiateVariableFont = lambda f, loc: real(f, {**loc, 'wght': wght})
    try:
        return _RAW(text, wdth)
    finally:
        instancer.instantiateVariableFont = real


def lettering(c, text, x0, x1, *a, wght=900, **kw):
    """B.lettering; nudges the span by hundredths when skia's path simplifier trips on a coincident edge."""
    keep = B.glyphs
    B.glyphs = lambda t, w: glyphs_at(t, w, wght)
    try:
        return _lettering(c, text, x0, x1, *a, **kw)
    finally:
        B.glyphs = keep


def _lettering(c, text, x0, x1, *a, **kw):
    for i in range(12):
        c.save()
        try:
            return B.lettering(c, text, x0 + .013 * i, x1 - .017 * i, *a, **kw)
        except RuntimeError:
            continue
        finally:
            c.restore()
    raise RuntimeError('lettering ' + text)


def archway(x, y, w, h):
    """Round-headed opening, foot on y, centred on x."""
    p = skia.Path()
    p.moveTo(x - w / 2, y); p.lineTo(x - w / 2, y - h + w / 2)
    p.arcTo(skia.Rect.MakeLTRB(x - w / 2, y - h, x + w / 2, y - h + w), 180, 180, False)
    p.lineTo(x + w / 2, y); p.close()
    return p


def open_line(*pts):
    return spline(list(pts), False)


# ------------------------------------------------------------------ ITALY
def cypress(c, x, y, w, h):
    p = spline([(x, y - h, 1), (x + w * .30, y - h * .74), (x + w * .5, y - h * .36), (x + w * .46, y - h * .12), (x + w * .2, y),
                (x - w * .2, y), (x - w * .46, y - h * .12), (x - w * .5, y - h * .36), (x - w * .30, y - h * .74)])
    dark = spline([(x + w * .02, y - h - 2, 1), (x + w * .10, y - h * .6), (x + w * .04, y - h * .3), (x + w * .12, y + 2, 1),
                   (x + w, y + 2, 1), (x + w, y - h, 1)])
    line(c, open_line((x, y - 2), (x, y + 12)), INK, 4.6 + 1)
    line(c, open_line((x, y - 2), (x, y + 12)), BROWN, 1.9)
    shape(c, p, GREEN, (dark, GREEN_D),
          (open_line((x - w * .24, y - h * .52), (x - w * .30, y - h * .30)), 0x9BE5B0, 1.6))


def italy(c):
    # hill
    hill = spline([(3, 118, 1), (3, 97), (18, 91), (50, 89), (84, 92), (105, 98), (107, 118, 1)])
    shape(c, hill, LIME, (spline([(54, 80, 1), (64, 96), (60, 120, 1), (120, 120, 1), (120, 80, 1)]), 0x78B04A))
    cypress(c, 27.5, 97, 13.5, 46)
    cypress(c, 12, 101, 17, 70)
    # the tower, drawn upright, then leant
    c.save()
    c.translate(49, 108.5); c.rotate(8.5)
    hw, tier = 15, 15.4
    shade = poly((5.2, -140), (40, -140), (40, 10), (5.2, 10))
    STONE_D = 0xF1C98F
    shape(c, poly((-hw, 6), (-hw, -16), (hw, -16), (hw, 6)), CREAM, (shade, STONE_D), (archway(0, 8, 8.4, 20.5), INK))
    for i in range(4):
        y = -16 - tier * i
        holes = [archway(x, y - .4, 4.3, 9.8) for x in (-10.8, -3.6, 3.6, 10.8)]
        shape(c, poly((-hw, y), (-hw, y - tier), (hw, y - tier), (hw, y)), CREAM, (shade, STONE_D), *[(h, INK) for h in holes])
    top = -16 - tier * 4
    shape(c, poly((-9.8, top), (-9.8, top - 12.5), (9.8, top - 12.5), (9.8, top)), CREAM, (shade, STONE_D),
          (archway(-4.4, top, 4.6, 8.6), INK), (archway(4.4, top, 4.6, 8.6), INK))
    for i in range(5):
        shape(c, rrect(-hw - 2.4, -16 - tier * i - 1.9, 2 * hw + 4.8, 3.9, 1.4), WHITE, (shade, STONE_D), w=2.0)
    shape(c, rrect(-12, top - 15.6, 24, 4.2, 1.5), RED, (shade, RED_D), w=2.0)
    c.restore()
    # pizza slice, point to the lower left
    c.save()
    c.translate(90, 76.5); c.rotate(15)
    slab = spline([(-20, -19, 1), (-10, -22.5), (0, -23.6), (10, -22.5), (20, -19, 1), (10.5, 6), (0, 32, 1), (-10.5, 6)])
    cheese = spline([(-18.6, -17, 1), (0, -21), (18.6, -17, 1), (12.6, -1), (11.6, 7), (9, 8.5), (7, 5.6), (4.6, 14), (4.0, 22), (1.4, 23.5), (-1.6, 20),
                     (-6, 11), (-8.2, 13.6), (-10.4, 11), (-10.4, 5), (-14, -5)])
    shape(c, slab, 0xF0A24B, (cheese, YEL), (tr(poly((3, -30), (30, -30), (30, 40), (-4, 40)), 4, 0), 0xF7AE2C),
          )
    c.save(); c.clipPath(slab, skia.ClipOp.kIntersect, True)
    for x, y, r in ((-6.8, -9.5, 5.2), (8.6, -7.2, 5.2), (0.6, 7.4, 4.8)):
        fill(c, circ(x, y, r), RED)
        line(c, circ(x, y, r), INK, 1.5)
        fill(c, circ(x - 1.5, y - 1.5, 1.2), 0xFF8A70)
    c.restore()
    line(c, slab)
    leaf = spline([(0, -5.6, 1), (3.2, -1), (0, 5.6, 1), (-3.2, -1)])
    for x, y, r in ((1.6, -4.2, 62),):
        shape(c, tr(leaf, x, y, r), GREEN, (tr(open_line((0, -3), (0, 3.4)), x, y, r), GREEN_D, 1.2), w=1.5)
    crust = spline([(-24.6, -19.6), (-20.5, -24.8), (-10.5, -28.4), (0, -29.6), (10.5, -28.4), (20.5, -24.8), (24.6, -19.6), (20.6, -16.4), (10.5, -19.6),
                    (0, -20.8), (-10.5, -19.6), (-20.6, -16.4)])
    shape(c, crust, 0xE98A3A, (spline([(-30, -14, 1), (-12, -22.4), (0, -24), (12, -22.4), (30, -14, 1), (30, -8, 1), (-30, -8, 1)]), 0xC96A2B),
          (open_line((-15, -23.6), (-9, -25.6)), 0xFFC98A, 1.7))
    c.restore()
    lettering(c, 'ITALY', 2, 110, lambda u: 107 - 3.4 * arc_top(u), lambda u: 134 - 3.4 * arc_top(u),
              0x3FD283, 0x1FA45F, wdth=118, gap=2.8)


# ------------------------------------------------------------------ NETHERLANDS
def tulip(c, x, y, foot, r, col, col_d, lean=0, leaf=1):
    stem = open_line((x, y + r * .7), (x - lean * .6, (y + foot) / 2), (x - lean, foot))
    line(c, stem, INK, 2.6 + W * 1.1)
    line(c, stem, GREEN, 2.3)
    fx, fy = x - lean, foot
    lf = spline([(fx, fy, 1), (fx + leaf * 2.4, fy - r * 1.1), (fx + leaf * 9.2, fy - r * 2.1, 1), (fx + leaf * 7.6, fy - r * .8), (fx + leaf * 2, fy + 3, 1)])
    shape(c, lf, GREEN, w=2.0)
    cup = spline([(-1.0, -.95, 1), (-.52, -.62), (0, -1.12, 1), (.52, -.62), (1.0, -.95, 1), (1.0, .1), (.55, .86), (0, .98), (-.55, .86), (-1.0, .1)])
    mid = spline([(0, -1.2, 1), (.56, -.36), (.48, .5), (0, 1.0, 1), (-.48, .5), (-.56, -.36)])
    a = lean * 1.2
    shape(c, tr(cup, x, y, a, r), col_d, (tr(mid, x, y, a, r), col), (tr(mid, x, y, a, r), INK, 1.5))


def netherlands(c):
    # meadow
    shape(c, spline([(0, 118, 1), (1, 98), (18, 94), (56, 92), (90, 93), (104, 96), (106, 118, 1)]), LIME)
    # canal house, stepped gable
    BR, BR_D = 0xEB5A41, 0xC43C33
    x0, x1, xm = 79, 109, 94
    st = [(x0, 118), (x0, 58), (x0 + 5, 58), (x0 + 5, 50.5), (x0 + 10, 50.5), (x0 + 10, 43), (x1 - 10, 43), (x1 - 10, 50.5), (x1 - 5, 50.5), (x1 - 5, 58), (x1, 58), (x1, 118)]
    house = poly(*st)
    win = []
    for wy in (71, 88.5):
        for wx in (xm - 6.4, xm + 6.4):
            r = rrect(wx - 4, wy, 8, 11.5, .8)
            win += [(r, YEL if (wx < xm) == (wy < 80) else CREAM), (r, INK, 1.7), (open_line((wx, wy), (wx, wy + 11.5)), INK, 1.3)]
    shape(c, house, BR, (open_line((x0, 64.5), (x1, 64.5)), INK, 1.7), (poly((xm + 11.6, 30), (130, 30), (130, 120), (xm + 11.6, 120)), BR_D),
          (circ(xm, 53.6, 3.3), CREAM), (circ(xm, 53.6, 3.3), INK, 1.7), *win)
    for a, b, y in ((x0 + 8.4, x1 - 8.4, 41), (x0 + 3.2, x0 + 10, 50.5), (x1 - 10, x1 - 3.2, 50.5), (x0 - 1.8, x0 + 5, 58), (x1 - 5, x1 + 1.8, 58)):
        shape(c, rrect(a, y - 1.6, b - a, 3.6, 1.1), CREAM, w=1.9)
    # mill
    mx, hy = 42.5, 41
    body = poly((mx - 9.4, 46), (mx + 9.4, 46), (mx + 16.5, 112), (mx - 16.5, 112))
    shape(c, body, TEAL, (poly((mx + 3, 30), (mx + 30, 30), (mx + 30, 120), (mx + 6, 120)), TEAL_D),
          (rrect(mx - 2.8, 61, 5.6, 8, 1), YEL), (rrect(mx - 2.8, 61, 5.6, 8, 1), INK, 1.7))
    shape(c, poly((mx - 14.4, 86), (mx + 14.4, 86), (mx + 17.5, 120), (mx - 17.5, 120)), CREAM,
          (poly((mx + 5.5, 70), (mx + 30, 70), (mx + 30, 120), (mx + 7, 120)), CREAM_D), (archway(mx + 1, 118, 9, 25), INK))
    shape(c, rrect(mx - 19.5, 83, 39, 4.8, 1.6), YEL_D)
    cap = spline([(mx - 11.6, 48, 1), (mx - 10.4, 38), (mx, 30), (mx + 10.4, 38), (mx + 11.6, 48, 1)])
    shape(c, cap, 0xB4583C, (poly((mx + 3, 20), (mx + 20, 20), (mx + 20, 60), (mx + 3, 60)), 0x8F3F31))
    # sails
    L = 38.5
    for a in (15, 105, 195, 285):
        c.save(); c.translate(mx, hy); c.rotate(a)
        sail = poly((0, -11), (10.2, -11), (10.2, -L), (0, -L))
        shape(c, sail, CREAM, (poly((5.1, -60), (20, -60), (20, 0), (5.1, 0)), 0xFFDDA6),
              *[(open_line((0, y), (12, y)), INK, 1.6) for y in (-18, -25, -31.8)], (open_line((5.1, -L), (5.1, -11)), INK, 1.6))
        line(c, open_line((0, 0), (0, -L - 1.5)), INK, 3.4)
        c.restore()
    shape(c, circ(mx, hy, 4.2), YEL)
    # tulips
    tulip(c, 19, 88, 114, 7.8, YEL, YEL_D, 2, 1)
    tulip(c, 5, 79, 114, 8.4, 0xFF7AB8, 0xE0508F, -2.5, .8)
    tulip(c, 69.5, 87, 114, 8.0, 0xFF7AB8, 0xE0508F, 1, -.8)
    lettering(c, 'NETHERLANDS', -3, 115, lambda u: 111.6 - 3.4 * arc_top(u), lambda u: 132 + 2.6 * arc_top(u),
              CREAM, 0xFF9A3D, wdth=72, gap=2.3, wght=720)


# ------------------------------------------------------------------ GERMANY
def pine(c, x, y, w, h, n=3):
    line(c, open_line((x, y - 4), (x, y + 10)), INK, 5.4)
    parts = []
    for i in range(n):
        t = i / n
        yb = y - h * t * .82
        ww = w / 2 * (1 - t * .68)
        hh = h * (.50 - .02 * i)
        parts.append(poly((x - ww, yb), (x, yb - hh), (x + ww, yb)))
    p = union(*parts)
    shape(c, p, GREEN, (poly((x + .6, y - h - 9), (x + w, y - h - 9), (x + w, y + 4), (x + 2.6, y + 4)), GREEN_D),
          *[(open_line((x - w / 2 * (1 - i / n * .68) * .42, y - h * i / n * .82 - 3.4), (x - w / 2 * (1 - i / n * .68) * .16, y - h * i / n * .82 - 9)), 0x9BE5B0, 1.5) for i in range(n - 1)])


VIO, VIO_D = 0x7E6CF0, 0x5A48C4


def turret(c, x, w, top, foot, roof, windows=(), flag=False):
    if flag:
        line(c, open_line((x, top - roof), (x, top - roof - 9)), INK, 2.0)
        shape(c, poly((x + .4, top - roof - 9.4), (x + 9.4, top - roof - 6.4), (x + .4, top - roof - 3.4)), RED, w=1.8)
    shape(c, poly((x - w / 2, top), (x + w / 2, top), (x + w / 2, foot), (x - w / 2, foot)), CREAM,
          (poly((x + w * .16, top - 3), (x + w, top - 3), (x + w, foot + 3), (x + w * .16, foot + 3)), CREAM_D),
          *[(archway(x + dx, y, ww, h), INK) for dx, y, ww, h in windows])
    r = w / 2 + 2.6
    cone = spline([(x - r, top + 1.6, 1), (x - r * .36, top - roof * .5), (x, top - roof, 1), (x + r * .36, top - roof * .5), (x + r, top + 1.6, 1)])
    shape(c, cone, VIO, (poly((x + .4, top - roof - 5), (x + 30, top - roof - 5), (x + 30, top + 5), (x + r * .34, top + 5)), VIO_D))


def battlement(x0, x1, y, foot, n):
    w = (x1 - x0) / (2 * n - 1)
    pts = [(x0, foot)]
    for i in range(n):
        a = x0 + 2 * i * w
        pts += [(a, y), (a + w, y)]
        if i < n - 1:
            pts += [(a + w, y + 4), (a + 2 * w, y + 4)]
    return poly(*pts, (x1, foot))


def germany(c):
    # back towers, keep, front wall
    turret(c, 53, 13, 34, 80, 24, [(0, 47, 4.6, 8)], flag=True)
    turret(c, 32.5, 12, 52, 90, 21, [(0, 65, 4.4, 7.5)])
    keep = poly((40, 88), (40, 55), (68, 55), (68, 88))
    shape(c, keep, CREAM, (poly((59, 40), (90, 40), (90, 100), (59, 100)), CREAM_D),
          *[(archway(x, 73, 4.6, 8.4), INK) for x in (47, 54, 61)])
    shape(c, spline([(36.5, 57, 1), (42.5, 45, 1), (65.5, 45, 1), (71.5, 57, 1)]), VIO, (poly((58, 40), (90, 40), (90, 60), (62, 60)), VIO_D))
    turret(c, 74.5, 13, 47, 90, 23, [(0, 61, 4.6, 8)])
    wall = battlement(27, 80, 77, 104, 7)
    shape(c, wall, CREAM, (poly((63, 60), (100, 60), (100, 110), (63, 110)), CREAM_D), (archway(51, 104, 11, 19), INK))
    # green rise behind the pretzel, then the castle hill
    rise = spline([(66, 114, 1), (68, 84), (78, 66), (92, 60), (102, 68), (107, 88), (107, 110, 1)])
    shape(c, rise, GREEN, (spline([(98, 50, 1), (98, 70), (102, 90), (98, 116, 1), (120, 116, 1), (120, 50, 1)]), GREEN_D))
    hill = spline([(2, 114, 1), (3, 99, 1), (18, 92), (34, 93), (50, 98), (66, 95), (86, 92), (108, 100, 1), (108, 114, 1)])
    shape(c, hill, LIME)
    pine(c, 21, 95, 20, 32, 3)
    pine(c, 8.6, 99, 19, 40, 3)
    # pretzel: one rope, knotted once
    c.save()
    c.translate(91, 77.5); c.rotate(9); c.scale(1.12, 1.12)
    DO, DO_L = 0xC96A2B, 0xF0A24B
    right = [(0, 14.6), (9, 11.8), (15, 3.4), (16.2, -6.8), (11.6, -14.6), (5, -13.8), (1.6, -7.4), (-1.6, -1.6), (-5.6, 4), (-10, 10)]
    left = [(-x, y) for x, y in right]
    def rope(pts, w=7.6, cap=skia.Paint.kButt_Cap):
        q = open_line(*pts)
        for col, ww in ((INK, w + W), (DO, w - W)):
            c.drawPath(q, skia.Paint(AntiAlias=True, Color=B.rgb(col), Style=skia.Paint.kStroke_Style, StrokeWidth=ww,
                                     StrokeCap=cap, StrokeJoin=skia.Paint.kRound_Join))
    def tip(pts, w=7.6):
        # rounded end laid over the belly: ink all round, then dough back up the strand
        line(c, open_line(*pts[-2:]), INK, w + W)
        line(c, open_line(*pts[-4:]), DO, w - W)
    rope(left[::-1][3:] + right[1:-3], cap=skia.Paint.kRound_Cap)
    tip(left)
    tip(right)
    rope(right[4:9])
    line(c, open_line(*right[3:]), DO, 7.6 - W)
    line(c, open_line((-9.6, -14.6), (-14, -11), (-15.8, -5), (-15, 2)), DO_L, 1.6)
    line(c, open_line((8.6, -14.4), (13.2, -12.4), (15.6, -7)), DO_L, 1.6)
    for x, y in ((-10.4, 9.4), (-2.4, 14.4), (3.4, 14.6), (10.2, 9.0), (15.2, 1.6), (-1.0, -2.4)):
        fill(c, circ(x, y, 1.1), WHITE)
    c.restore()
    lettering(c, 'GERMANY', 2, 110, lambda u: 103 - 3.0 * u - 2.6 * arc_top(u), lambda u: 127 - 3.0 * u + 2.0 * arc_top(u),
              0xF9533F, YEL, wdth=88, gap=2.4, split=0.54, wght=840)


# ------------------------------------------------------------------ GREECE
def _rnd(p, closed=True): return B.spline(p, closed, .28)
def _curve(*p): return _rnd(list(p), False)
def _minus(a, b): return skia.Op(a, b, skia.PathOp.kDifference_PathOp)


def greece(c):
    """Second pass (v9): one hero, a great blue dome against a low sun; column and bougainvillea serve it."""
    ol, arch, CR_D = open_line, archway, CREAM_D
    sun = circ(32, 37, 23); shape(c, sun, YEL, (_minus(sun, circ(27.6, 32.6, 23.6)), YEL_D))
    sea = _rnd([(1, 120, 1), (2, 84), (9, 79.5), (56, 78), (102, 80), (110, 85), (111, 120, 1)]); shape(c, sea, SKY, (_rnd([(0, 92, 1), (30, 90), (112, 92, 1), (112, 122, 1), (0, 122, 1)]), BLUE))
    x = 67; r = 30.5; y0 = 48                                       # the dome: 61 wide, half as wide again as the old one, twice its area and more
    base = poly((x - 31, 122), (x - 30, 64), (x + 30, 64), (x + 31, 122))
    shape(c, base, WHITE, (poly((x + 7, 50), (120, 50), (120, 124), (x + 8, 124)), SNOW_D), (arch(x - 13, 120, 17, 44), BLUE), (_minus(arch(x - 13, 120, 17, 44), tr(arch(x - 13, 120, 17, 44), -4.5, 0)), BLUE_D), (arch(x - 13, 120, 17, 44), INK, 2.0), (ol((x - 13, 78), (x - 13, 120)), INK, 1.5))
    drum = poly((x - 26, 48), (x + 26, 48), (x + 26, 64), (x - 26, 64))
    shape(c, drum, WHITE, (poly((x + 7, 40), (120, 40), (120, 70), (x + 7, 70)), SNOW_D), *[(arch(x + d, 63.4, 6, 10), INK) for d in (-18, -6, 6, 18)])
    shape(c, rrect(x - 33, 61.4, 66, 5.2, 1.8), WHITE, (poly((x + 7, 50), (120, 50), (120, 80), (x + 7, 80)), SNOW_D))
    dome = skia.Path(); dome.moveTo(x - r, y0); dome.arcTo(skia.Rect.MakeLTRB(x - r, y0 - 35, x + r, y0 + 35), 180, 180, False); dome.close()
    line(c, ol((x, 13), (x, 4)), INK, 3.0)
    shape(c, dome, BLUE, (_rnd([(x + 3, 6, 1), (x + 12, 20), (x + 16, 34), (x + 15, 50, 1), (120, 50, 1), (110, 0, 1)]), BLUE_D), (ol((x - 22.5, 40), (x - 19, 29.5), (x - 10.5, 21)), 0x9CC6FA, 2.8), (ol((x - 6.4, 19), (x - 4.4, 18.2)), 0x9CC6FA, 2.8))
    shape(c, circ(x, 3.6, 3.7), YEL)
    shape(c, rrect(x - r - 3, y0 - 2.6, 2 * r + 6, 5.4, 2), WHITE, (poly((x + 7, 30), (120, 30), (120, 60), (x + 7, 60)), SNOW_D))
    # column, a shade shorter than the dome's foot, so the dome leads
    q = 18
    shape(c, poly((q - 9.6, 122), (q - 8.6, 58), (q + 8.6, 58), (q + 9.6, 122)), CREAM, (poly((q + 3, 50), (q + 20, 50), (q + 20, 124), (q + 3.6, 124)), CR_D), *[(ol((q + d, 62), (q + d * 1.1, 122)), INK, 1.5) for d in (-3.6, 2.6)])
    shape(c, rrect(q - 12, 50.5, 24, 8.4, 1), CREAM, (poly((q + 3, 40), (q + 20, 40), (q + 20, 62), (q + 3, 62)), CR_D))
    for s in (-1, 1): shape(c, circ(q + s * 11, 57, 5.3), CREAM if s < 0 else CR_D, (circ(q + s * 11, 57, 1.8), INK))
    shape(c, rrect(q - 15.4, 46, 30.8, 5.4, 1.5), CREAM, (poly((q + 4, 40), (q + 20, 40), (q + 20, 60), (q + 4, 60)), CR_D))
    # bougainvillea over the right shoulder of the house
    lf = B.spline([(0, 0, 1), (4, -5.6), (0, -13, 1), (-4, -5.6)])
    for lx, ly, a in ((82, 90, -84), (92, 73, -22), (109, 72, 46), (109, 85, 88)): shape(c, tr(lf, lx, ly, a), GREEN, (tr(poly((0, 2), (0, -15), (6, -15), (6, 2)), lx, ly, a), GREEN_D), w=2.0)
    def floret(x, y, r, rot, col, col_d):                          # three papery petals and a small cream flower, as bougainvillea has
        pet = _rnd([(0, .5, 1), (-.62, .1), (-.72, -.5), (-.36, -.92), (0, -1.0), (.36, -.92), (.72, -.5), (.62, .1)]); u = union(*[tr(pet, x, y, rot + 120 * i, r) for i in range(3)])
        shape(c, u, col, *[(tr(_curve((0, -.3), (0, -.72)), x, y, rot + 120 * i, r), col_d, 1.6) for i in range(3)])
        for i in range(3): line(c, tr(_curve((0, -.30), (0, -.62)), x, y, rot + 60 + 120 * i, r), INK, 1.5)
        fill(c, circ(x, y, r * .21), CREAM)
    P1, P2 = (0xFF7AB8, 0xE0508F), (0xFF9CCB, 0xF26D9F)
    for x, y, r, rot, pc in ((102.5, 76, 10.4, 20, P2), (87.5, 80.5, 10.2, -20, P1), (103, 93, 10.6, 50, P1), (89.5, 96, 10, 0, P2)): floret(x, y, r, rot, *pc)
    lettering(c, 'GREECE', 2, 110, lambda u: 104.5 + 2 * u - 2.6 * arc_top(u), lambda u: 130 + 2 * u + 1.2 * arc_top(u), WHITE, SKY, wdth=94, gap=2.6)


B.ART.update({'italy': (italy, -1.5), 'netherlands': (netherlands, 1.2), 'germany': (germany, -1.2), 'greece': (greece, -1.8)})


def draw(canvas, country, cx, cy, size):
    B.draw(canvas, country, cx, cy, size)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    pos = [(110, 92), (292, 92), (110, 268), (292, 268)]
    B._page(1206, 1080, 3, [(k, x, y, 112) for k, (x, y) in zip(COUNTRIES, pos)], f'{OUT}/proof-europe_central.png')
    B._page(900, 900, 6, [('greece', 75, 74, 114)], f'{OUT}/large-greece.png')
    for k in COUNTRIES + ['japan', 'mexico', 'peru']:
        b = B._bounds(k); print(k, 'height at 112 wide: %.1f' % (112 * (b[3] - b[2]) / (b[1] - b[0])))
