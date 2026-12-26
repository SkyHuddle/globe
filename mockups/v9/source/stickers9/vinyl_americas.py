"""Real vinyl stickers, group "americas": USA, Canada, Costa Rica, Bahamas.

The ink weight, lettering, die-cut, laminate, edge and shadow are all style_b's own code.
draw(canvas, country, cx, cy, size) is the same call as style_b.draw.
"""
import math, os, sys
import numpy as np
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import style_b as B
from style_b import (poly, circ, rrect, union, tr, fill, line, shape, lettering, INK, CREAM, RED, RED_D,
                     YEL, YEL_D, PINK, PINK_D, BLUE, BLUE_D, TEAL, TEAL_D, SNOW_D, W)

COUNTRIES = ['united_states', 'canada', 'costa_rica', 'bahamas']
OUT = '/home/user/v2/out/v9/v3/vinyl'
WHITE, MINT = 0xFFFFFF, 0x8FE0C2
WOOD, WOOD_D = 0x8A4B43, 0x6A3440          # style_b's branch brown and its shade
ROCK, ROCK_D, ROCK_L = 0xF0713F, 0xCC4F33, 0xFF9A5C
LEAF, LEAF_D = 0x9CCB57, 0x6FA63F
AQUA, AQUA_D = 0x4FD0CB, 0x1FA5A9


# ------------------------------------------------------------------ helpers
def spline(pts, closed=True):
    return B.spline(pts, closed, 0.30)      # shorter handles: rounder curves on these larger, simpler shapes


def cut(a, b):
    return skia.Op(a, b, skia.PathOp.kDifference_PathOp)


def both(a, b):
    return skia.Op(a, b, skia.PathOp.kIntersect_PathOp)


def tube(path, w):
    """A stroked path as an outline, so it can be joined to other shapes."""
    out = skia.Path()
    skia.Paint(Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeCap=skia.Paint.kRound_Cap,
               StrokeJoin=skia.Paint.kRound_Join).getFillPath(path, out, None, 16)
    return skia.Simplify(out)


def oval(x, y, rx, ry, rot=0):
    p = skia.Path()
    p.addOval(skia.Rect.MakeLTRB(-rx, -ry, rx, ry))
    return tr(p, x, y, rot)


def arc(*pts):
    return spline(pts, False)


def eye(c, x, y, r=2.5):
    fill(c, oval(x, y, r, r * 1.12), INK)
    fill(c, circ(x - r * .28, y - r * .4, r * .36), WHITE)


def star(x, y, r, rot=0):
    return poly(*[(x + math.sin(math.radians(rot + 36 * i)) * r * (1 if i % 2 == 0 else .46),
                   y - math.cos(math.radians(rot + 36 * i)) * r * (1 if i % 2 == 0 else .46)) for i in range(10)])


def pine(c, x, base, h, w):
    """Three skirts, light from the left like the pagoda roofs."""
    line(c, arc((x, base), (x, base - h * .3)), INK, 3.4 + W)
    line(c, arc((x, base), (x, base - h * .3)), WOOD, 3.4 - .9)
    for a, b, k in ((.12, .52, 1), (.36, .76, .80), (.60, 1.0, .58)):
        y0, y1, q = base - h * a, base - h * b, w * k
        s = spline([(x, y1, 1), (x + q * .38, y0 - h * .13), (x + q, y0, 1), (x + q * .5, y0 + 1.6), (x, y0 + 2.2),
                    (x - q * .5, y0 + 1.6), (x - q, y0, 1), (x - q * .38, y0 - h * .13)])
        shape(c, s, TEAL, (poly((x + .5, y1 - 2), (x + q + 9, y1 - 2), (x + q + 9, y0 + 6), (x + 2.2, y0 + 6)), TEAL_D))


# ------------------------------------------------------------------ USA: bald eagle, red rock arch, pine
def united_states(c):
    # night sky with stars
    sky = circ(48, 40, 36)
    shape(c, sky, BLUE, (cut(sky, circ(41, 34, 37)), BLUE_D),
          *[(star(*q), CREAM) for q in ((19.5, 36, 4.6, -10), (29.5, 17.5, 4.9, 8), (48, 10.4, 3.8, -6), (66, 15.5, 4.6, 12))])
    # arch
    outer = spline([(70, 124, 1), (71, 90), (69, 76), (74, 66), (86, 62), (99, 63), (106.5, 70), (107, 82), (107, 94), (104.5, 106), (102, 124, 1)])
    hole = spline([(81.5, 124, 1), (82.5, 98), (82.5, 86), (89, 77), (96, 80.5), (97.5, 89), (96, 100), (98.5, 124, 1)])
    arch = cut(outer, hole)
    shape(c, arch, ROCK, (poly((97, 55), (120, 55), (120, 120), (96, 120), (98, 90)), ROCK_D),
          (arc((66, 71.5), (84, 69.5), (99, 71), (112, 70)), ROCK_L, 2.4))
    pine(c, 12.5, 106, 56, 13)
    # eagle: body, then the white head with its torn feather edge
    body = spline([(29, 52, 1), (23, 66), (20.5, 84), (21, 112, 1), (79, 112, 1), (77, 92), (70, 74), (62, 56, 1)])
    shape(c, body, WOOD, (spline([(66, 50, 1), (60, 70), (64, 90), (58, 114, 1), (100, 114, 1), (90, 50, 1)]), WOOD_D),
          *[(arc((x - 3.6, y - 1.4), (x, y + 1.6), (x + 3.6, y - 1.4)), INK, 1.5) for x, y in
            ((26, 80), (37, 87), (49, 91), (61, 87), (27, 93), (70, 95))])
    low = spline([(60, 46, 1), (77, 48.5), (76, 53.5), (69, 56.5), (60, 56, 1)])
    shape(c, low, YEL_D)
    head = spline([(66, 27, 1), (56, 19.5), (44, 18), (32, 24), (25.5, 36), (23, 50), (18.5, 66, 1), (26, 63.5), (28.5, 76, 1), (35, 69),
                   (40, 82, 1), (46, 71.5), (54, 82, 1), (58, 70), (68, 73, 1), (67, 62), (66, 50, 1)])
    shade = spline([(23, 46, 1), (30, 56), (44, 60), (56, 57), (70, 50, 1), (72, 90, 1), (10, 90, 1), (10, 60, 1)])
    shape(c, head, WHITE, (shade, SNOW_D))
    beak = spline([(62, 26, 1), (72, 24.5), (82, 28.5), (88.5, 38), (88, 53, 1), (83, 46.5), (76, 46.5), (62, 48.5, 1), (59, 38)])
    shape(c, beak, YEL, (spline([(58, 41, 1), (72, 39), (84, 40), (92, 46, 1), (90, 60, 1), (58, 60, 1)]), YEL_D))
    line(c, arc((72, 46.8), (62, 48.6), (53, 51.6)), INK, W * .85)
    line(c, arc((69.5, 34.4), (72.5, 33.6)), INK, 1.7)
    # the stare
    fill(c, circ(52.5, 36, 4.3), INK)
    fill(c, circ(52.8, 36.2, 3.0), YEL)
    fill(c, circ(53.6, 36, 1.75), INK)
    fill(c, circ(53.0, 35.3, .6), WHITE)
    line(c, arc((43.5, 30.6), (50, 30.8), (59, 34.6)), INK, 2.9)
    lettering(c, 'USA', 4, 108, lambda u: 101 - 3.5 * np.sin(np.pi * np.clip(u, 0, 1)), lambda u: 130 - 3.5 * np.sin(np.pi * np.clip(u, 0, 1)),
              CREAM, 0x5B97F2, wdth=118, gap=3.0)


# ------------------------------------------------------------------ CANADA: beaver, maple leaf, snowy peak, pines
def maple(x, y, s, rot):
    h = [(0, -1.0), (.17, -.66), (.38, -.78), (.30, -.28), (.55, -.52), (.62, -.36), (.92, -.42), (.80, -.14), (.96, -.02),
         (.52, .30), (.58, .46), (.08, .40)]
    pts = h + [(-a, b) for a, b in h[::-1][:-1]]
    p = poly(*pts)
    # soften the points the way a vinyl cutter would
    q = skia.Path()
    skia.Paint(PathEffect=skia.CornerPathEffect.Make(.09)).getFillPath(p, q)
    return tr(q, x, y, rot, s)


def canada(c):
    # peak
    m = spline([(4, 112, 1), (0.5, 98), (3, 78), (10, 56), (16, 42), (17, 36, 1), (22, 27), (30, 6, 1), (42, 24), (56, 46), (72, 76), (80, 112, 1)])
    sh = spline([(30, 0, 1), (30, 18), (37, 34), (33, 50), (43, 68), (44, 114, 1), (110, 114, 1), (80, 40, 1)])
    snow = spline([(30, 0, 1), (60, 10, 1), (62, 58, 1), (36, 56, 1), (31, 50, 1), (28.5, 58), (25, 66),
                   (20.5, 52, 1), (17, 58), (13.5, 63), (10.5, 55, 1), (2, 62, 1), (2, 10, 1)])
    shape(c, m, BLUE, (sh, BLUE_D), (snow, WHITE), (both(snow, sh), SNOW_D), (snow, INK, W * .85))
    # leaf
    lx, ly, ls, lr = 78.5, 29.5, 35, 13
    lf = maple(lx, ly, ls, lr)
    stem = tr(arc((0, .3), (.13, .62), (.36, .84)), lx, ly, lr, ls)
    line(c, stem, INK, 2.6 + W); line(c, stem, RED_D, 1.7)
    vein = lambda *p: tr(arc(*p), lx, ly, lr, ls)
    half = tr(poly((0, -1.2), (1.3, -1.2), (1.3, 1), (0, 1)), lx, ly, lr, ls)
    shape(c, lf, RED, (half, RED_D), *[(vein((0, .36), q), 0xFF8A6B, 1.5) for q in ((0, -.66), (-.58, -.2), (.58, -.2))])
    pine(c, 11.5, 106, 51, 11.5)
    # tail
    t = tr(spline([(0, 6, 1), (-6, -4), (-12, -20), (-10.5, -36), (0, -43), (10.5, -36), (12, -20), (6, -4)]), 72, 106, 47)
    hatch = [(tr(arc((x, -48), (x + 26 * s, 6)), 72, 106, 47), INK, 1.4) for s, xs in ((1, (-24, -16, -8, 0)), (-1, (24, 16, 8, 0))) for x in xs]
    shape(c, t, WOOD, *hatch)
    # body
    FUR, FUR_D, FUR_L = 0xB4683F, 0x8A4B43, 0xF0CFA0
    body = spline([(50, 62), (33, 72), (26, 90), (28, 112, 1), (74, 112, 1), (76, 90), (68, 72)])
    shape(c, body, FUR, (spline([(66, 60, 1), (62, 80), (68, 114, 1), (90, 114, 1), (90, 60, 1)]), FUR_D),
          (oval(50.5, 98, 14.5, 20), FUR_L))
    # head
    for ex in (33.5, 67.5):
        shape(c, circ(ex, 46, 5.6), FUR, (circ(ex, 47, 2.8), FUR_D))
    head = spline([(50.5, 39), (37, 42.5), (28.5, 54), (27.5, 66), (36, 76), (50.5, 78.5), (65, 76), (73.5, 66), (72.5, 54), (64, 42.5)])
    shape(c, head, FUR, (spline([(62, 36, 1), (66, 52), (62, 66), (54, 80, 1), (90, 80, 1), (90, 36, 1)]), FUR_D))
    shape(c, rrect(45.9, 70, 9.2, 10.4, 1.6), WHITE, (arc((50.5, 68), (50.5, 82)), INK, 1.4))
    muz = union(oval(43.5, 66.6, 9, 7), oval(57.5, 66.6, 9, 7), oval(50.5, 63, 8, 6))
    shape(c, muz, FUR_L)
    line(c, arc((50.5, 62), (50.5, 70.6)), INK, 1.5)
    fill(c, oval(50.5, 60.2, 5.4, 3.9), INK)
    fill(c, oval(48.9, 58.8, 1.5, .8, -12), WHITE)
    eye(c, 39.4, 54.6, 2.7); eye(c, 61.6, 54.6, 2.7)
    fill(c, circ(33.6, 61.4, 2.3), PINK); fill(c, circ(67.4, 61.4, 2.3), PINK)
    # paws on the belly
    for s in (-1, 1):
        a = tube(tr(arc((-19.5, 82), (-16, 92), (-7.5, 91)), 50.5, 0, 0, 1, s * 1), 7.5)
        shape(c, a, FUR_D if s > 0 else FUR)
        for d in (6.4, 9.2):
            line(c, arc((50.5 - s * d, 92.6), (50.5 - s * d, 94.0)), INK, 1.2)
    lettering(c, 'CANADA', 2, 110, lambda u: 101.5 - 4 * np.sin(np.pi * np.clip(u, 0, 1)), lambda u: 125 + 1.5 * np.sin(np.pi * np.clip(u, 0, 1)),
              CREAM, RED, wdth=86, gap=2.4)


# ------------------------------------------------------------------ COSTA RICA: red-eyed tree frog, volcano, jungle leaves
def monstera(c, x, y, s, rot, col, col_d):
    p = spline([(0, .55, 1), (-.45, .62), (-.86, .28), (-.88, -.25), (-.5, -.78), (0, -1.05, 1), (.5, -.78), (.88, -.25), (.86, .28), (.45, .62)])
    p = cut(p, spline([(0, .28, 1), (.12, .5), (.2, .9, 1), (-.2, .9, 1), (-.12, .5)]))
    for sd in (-1, 1):
        for yy, a in ((-.28, -26), (.22, -6)):
            n = spline([(.36, 0, 1), (.7, -.13), (1.3, -.26, 1), (1.3, .26, 1), (.7, .13)])
            p = cut(p, tr(n, 0, yy, a if sd > 0 else -a, 1, sd))
    q = tr(p, x, y, rot, s)
    shape(c, q, col, (tr(poly((0, -2), (2, -2), (2, 2), (0, 2)), x, y, rot, s), col_d),
          (tr(arc((0, .3), (0, -.66)), x, y, rot, s), INK, 1.5))


FROG, FROG_D, FROG_L = 0x9BE04E, 0x5DB43C, 0xEAF7A8
GRN, GRN_D = 0x34B96F, 0x1C8A58


def _rnd(p, closed=True): return B.spline(p, closed, .28)
def _curve(*p): return _rnd(list(p), False)
def _arch(u): return np.sin(np.pi * np.clip(u, 0, 1))
def mirror(p, cx): q = skia.Path(p); m = skia.Matrix(); m.setScale(-1, 1); m.postTranslate(2 * cx, 0); q.transform(m); return q


def costa_rica(c):
    """Second pass (v9): the red-eyed tree frog (Brazil keeps the toucan)."""
    c.save(); c.translate(3, 4)                                      # volcano, as it was, a little lower
    pl = union(circ(83, 13, 7.2), circ(93.5, 8.5, 8.6), circ(102.5, 15.5, 6.8), circ(91.5, 19, 7.2)); shape(c, pl, CREAM, (spline([(74, 18, 1), (88, 20.5), (98, 17.5), (112, 12, 1), (112, 28, 1), (76, 28, 1)]), 0xF0CFA0))
    v = spline([(55, 86, 1), (66, 64), (77, 42), (83, 25, 1), (90, 27.5), (97, 25, 1), (102, 44), (104, 66), (105, 86, 1)]); sh = spline([(94, 18, 1), (92, 40), (97, 58), (94, 74), (99, 102, 1), (124, 102, 1), (124, 18, 1)])
    lava = spline([(80, 18, 1), (100, 18, 1), (99.5, 34, 1), (97, 37), (94.5, 34), (92.5, 37), (91.5, 48), (88.5, 51), (86, 46), (85, 37), (82, 40), (78, 37, 1)]); shape(c, v, TEAL, (sh, TEAL_D), (lava, RED), (lava, INK, W * .85)); c.restore()
    monstera(c, 10, 68, 21, -32, GRN, GRN_D); monstera(c, 99, 78, 22, 34, GRN, GRN_D)
    b = _curve((3, 97), (28, 93), (68, 94), (104, 89)); line(c, b, INK, 7 + W); line(c, b, WOOD, 7 - W + .6)
    cx = 48; ORG, ORG_D = 0xFF9A3D, 0xE97722
    def pair(p): return (p, mirror(p, cx))
    # folded back legs: the blue-and-yellow flank is what makes this frog this frog
    thigh = _rnd([(28, 62), (15, 66), (9.5, 78), (14, 90), (26, 93), (34, 84), (36, 70)])
    for i, p in enumerate(pair(thigh)):
        bars = [_curve((17, 88), (21, 80), (29, 76)), _curve((23.6, 91.5), (27, 85), (33, 81))]; inn = _rnd([(18, 95, 1), (15, 84), (24, 75), (38, 72, 1), (40, 97, 1)])
        shape(c, p, FROG if i == 0 else FROG_D, (inn if i == 0 else mirror(inn, cx), BLUE), *[(q if i == 0 else mirror(q, cx), YEL, 2.8) for q in bars])
    body = _rnd([(33, 60), (28, 76), (31, 90), (48, 95), (65, 90), (68, 76), (63, 60)]); shape(c, body, FROG_L, (_rnd([(60, 56, 1), (58, 74), (52, 98, 1), (80, 98, 1), (80, 56, 1)]), 0xCFE27A))
    # arms down to the branch, orange hands with round pads
    arm = _rnd([(27.5, 64), (24.5, 76), (28, 90), (32, 96), (37.5, 95), (37, 86), (36.5, 76), (39, 68)])
    for i, p in enumerate(pair(arm)): shape(c, p, FROG if i == 0 else FROG_D)
    for i in (0, 1):
        for x1, y1 in ((25.4, 95.6), (32.2, 99.0), (39.2, 97.4)):
            for ww, col in ((3 + W, INK), (3 - .3, ORG if i == 0 else ORG_D)):
                x0, xx = (32.5, x1) if i == 0 else (2 * cx - 32.5, 2 * cx - x1); line(c, _curve((x0, 91), (xx, y1)), col, ww); fill(c, circ(xx, y1, 3.0 + (W / 2 if col == INK else -W / 2 + .3)), col)
        x0 = 32.5 if i == 0 else 2 * cx - 32.5; fill(c, circ(x0, 91, 2.6), ORG if i == 0 else ORG_D)
    # head: wide, one line of a smile from side to side
    head = _rnd([(48, 33.5), (33, 34.5), (19, 43), (13.5, 54.5), (19, 65), (33, 71.5), (48, 73), (63, 71.5), (77, 65), (82.5, 54.5), (77, 43), (63, 34.5)])
    for s in (-1, 1): shape(c, circ(cx + s * 22.5, 36.5, 14.2), FROG if s < 0 else FROG_D)
    shape(c, head, FROG, (_rnd([(66, 28, 1), (71, 44), (68, 58), (58, 76, 1), (96, 76, 1), (96, 28, 1)]), FROG_D), (_rnd([(8, 57, 1), (22, 61.6), (48, 64.6), (74, 61.6), (88, 57, 1), (88, 80, 1), (8, 80, 1)]), FROG_L), (both(_rnd([(8, 57, 1), (22, 61.6), (48, 64.6), (74, 61.6), (88, 57, 1), (88, 80, 1), (8, 80, 1)]), poly((66, 50), (62, 78), (98, 78), (98, 50))), 0xCFE27A))
    line(c, _curve((16.4, 58.2), (22, 61.6), (48, 64.6), (74, 61.6), (79.6, 58.2)), INK, 2.0)
    for s in (-1, 1):
        fill(c, oval(cx + s * 3.6, 47, .95, 1.4, s * 18), INK); fill(c, circ(cx + s * 25, 54.4, 2.7), 0xFF8F9E)
        ex, ey = cx + s * 22.5, 35.6; fill(c, circ(ex, ey, 10.6), INK); fill(c, circ(ex, ey, 9.2), RED); c.save(); c.clipPath(circ(ex, ey, 9.2), skia.ClipOp.kIntersect, True); fill(c, cut(circ(ex, ey, 9.4), circ(ex - 2.2, ey - 2.4, 9.6)), RED_D); c.restore()
        fill(c, oval(ex, ey, 2.7, 7.0), INK); fill(c, circ(ex - 3.6, ey - 3.8, 2.1), WHITE)
    fill(c, poly((14, 114), (98, 114), (96, 136), (16, 136)), INK)
    lettering(c, 'COSTA', 3, 109, lambda u: 105 - 3 * _arch(u), lambda u: 123.5 - 3 * _arch(u), 0xFFE07A, 0xFF9A3D, wdth=108, gap=2.4)
    lettering(c, 'RICA', 14, 98, lambda u: 128.5 - 3 * _arch(u), lambda u: 147 - 3 * _arch(u), 0xFFE07A, 0xFF9A3D, wdth=112, gap=2.4)


# ------------------------------------------------------------------ BAHAMAS: flamingo, palm, conch, waves
def bahamas(c):
    sun = circ(40, 27, 28)
    shape(c, sun, YEL, (cut(sun, circ(34, 22, 29)), YEL_D))
    # palm
    tk = arc((88, 104), (94, 84), (94, 64), (89, 44))
    line(c, tk, INK, 6.4 + W); line(c, tk, WOOD, 6.4 - W + .6)
    for x, y in ((94.4, 76), (94.2, 67), (92.6, 57.5)):
        line(c, arc((x - 2.4, y + .6), (x + 2.4, y - .6)), INK, 1.5)
    def frond(l, w):
        return spline([(0, -2.4, 1), (l * .32, -w * 1.1), (l * .72, -w * .75), (l, w * .95, 1), (l * .84, w * .42), (l * .73, w * .2, 1), (l * .68, w * .95, 1),
                       (l * .56, w * .34), (l * .45, w * .15, 1), (l * .40, w * .85, 1), (l * .24, w * .4), (0, 2.4, 1)])
    for rot, l, w, sx, col in ((58, 24, 8, 1, LEAF_D), (58, 24, 8, -1, LEAF_D), (18, 25, 9, 1, LEAF), (18, 25, 9, -1, LEAF), (-34, 23, 8, 1, LEAF), (-34, 23, 8, -1, LEAF)):
        shape(c, tr(frond(l, w), 88.5, 41, rot * sx, 1, sx), col)
    for x, y in ((85.4, 45.4), (91.8, 45.8)):
        shape(c, circ(x, y, 3.3), WOOD)
    # waves
    def wave(y, amp, n, ph, x0, x1):
        step, p = 112 / n, [(-60, 130, 1), (-60, y, 1)]
        for i in range(-2, n + 2):
            x = i * step + ph
            p += [(x, y + amp * .5), (x + step * .5, y + amp * .1), (x + step * .92, y - amp, 1), (x + step * .84, y - amp * .1)]
        return both(spline(p + [(170, y, 1), (170, 130, 1)]), rrect(x0, 40, x1 - x0, 76, 5))
    w1 = wave(86, 6, 4, -9, 2, 110)
    # legs stand in the water
    c.save(); c.translate(0, -9)
    for l in (arc((44, 80), (45, 112)), B.spline([(37, 80), (29.5, 91, 1), (43, 98)], False)):
        line(c, l, INK, 2.6 + W); line(c, l, PINK_D, 2.0)
    # flamingo
    neck = arc((54, 75), (65, 68), (67, 56), (57, 45), (46, 35), (46, 22), (57, 16.5))
    body = spline([(62, 70), (54, 61), (40, 58), (24, 64), (6, 79, 1), (22, 83), (40, 87), (56, 83)])
    bird = union(body, tube(neck, 10), oval(57, 18, 8.6, 7.2, 8))
    shape(c, bird, PINK, (spline([(4, 82, 1), (24, 78), (44, 80), (58, 76), (69, 62), (76, 90, 1), (10, 94, 1)]), PINK_D))
    wing = spline([(53, 68, 1), (41, 62.5), (25, 67), (3, 80, 1), (19, 78.5), (22, 81.5, 1), (30, 77.5), (36, 81, 1), (46, 77)])
    shape(c, wing, 0xFF7E9E, w=W * .85)
    bill = spline([(61, 11.5, 1), (70, 13.5), (76, 21), (74.5, 32.5, 1), (68, 29), (63.5, 23.8), (59, 23.6, 1), (60, 17)])
    shape(c, bill, CREAM, (spline([(84, 17, 1), (68, 22), (61, 30, 1), (84, 42, 1)]), INK))
    eye(c, 55, 16, 2.2)
    c.restore()
    shape(c, w1, AQUA, (tr(w1, 0, 8.5), AQUA_D), (tr(w1, 0, 3.2), WHITE, 1.7))
    # conch
    c.save(); c.translate(94, 88.5); c.rotate(-8); c.scale(1.06, 1.06)
    shell = spline([(-18, -1, 1), (-13.5, -6.5), (-10, -6.5, 1), (-6.5, -12), (-2.5, -10, 1), (2.5, -15.5), (7.5, -10.5, 1), (14, -9), (18.5, 1), (16, 9), (6, 13),
                    (-4, 11.5), (-11, 6)])
    shape(c, shell, 0xFFD9B8, (arc((-10, -7), (-12, -1), (-9.5, 6)), INK, 1.5), (arc((-2.5, -10), (-6, -4), (-5.5, 1)), INK, 1.5))
    mouth = spline([(18.5, 1, 1), (9, -4), (-2, -1), (-7, 5.5), (0, 10.5), (7, 13, 1), (15, 10)])
    shape(c, mouth, PINK_D, (spline([(16, 3, 1), (7, 0.5), (-1, 3.6), (4, 7), (11, 7)]), 0xC9406B), w=W * .85)
    c.restore()
    lettering(c, 'BAHAMAS', 0, 112, lambda u: 103 - 4 * np.sin(np.pi * np.clip(u, 0, 1)), lambda u: 127 - 4 * np.sin(np.pi * np.clip(u, 0, 1)),
              CREAM, AQUA, wdth=74, gap=2.2)


B.ART.update({'united_states': (united_states, -1.8), 'canada': (canada, 1.5), 'costa_rica': (costa_rica, -1.5), 'bahamas': (bahamas, 1.8)})


def draw(canvas, country, cx, cy, size):
    B.draw(canvas, country, cx, cy, size)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    B._page(1206, 1080, 3, [(k, x, y, 112) for k, (x, y) in zip(COUNTRIES, ((110, 92), (292, 92), (110, 268), (292, 268)))],
            f'{OUT}/proof-americas.png')
    B._page(900, 900, 6, [('canada', 75, 74, 114)], f'{OUT}/large-canada.png')
    for k in COUNTRIES:
        b = B._bounds(k)
        print(k, 'height at 112 wide: %.1f' % (112 * (b[3] - b[2]) / (b[1] - b[0])))
