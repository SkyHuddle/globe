"""Second pass on five stickers, in the set's own hand: style_b's ink weight, flat tones, lettering and palette. Japan, Greece, United Kingdom, Costa Rica, Colombia.
Only the drawings change here; the vinyl (white border, sheen, edge, shadow) is still style_b's, and p_stickers_vinyl.py brings the calmer cut line."""
import sys, math; sys.path[:0] = ['/home/user/v2/stickers9']
import numpy as np, skia
import style_b as B, vinyl_americas as AM, vinyl_europe_west as EW, vinyl_europe_central as EC, vinyl_mixed as MX
from style_b import poly, circ, rrect, union, tr, fill, line, shape, INK, CREAM, RED, RED_D, YEL, YEL_D, PINK, PINK_D, BLUE, BLUE_D, TEAL, TEAL_D, SNOW_D, W
WHITE, LIME, GRN, GRN_D = 0xFFFFFF, 0x9CCB57, 0x34B96F, 0x1C8A58
sin = lambda u: np.sin(np.pi * np.clip(u, 0, 1))
def rnd(pts, closed=True): return B.spline(pts, closed, .28)
def curve(*p): return rnd(list(p), False)
def minus(a, b): return skia.Op(a, b, skia.PathOp.kDifference_PathOp)
def both(a, b): return skia.Op(a, b, skia.PathOp.kIntersect_PathOp)
def oval(x, y, rx, ry, rot=0): p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(-rx, -ry, rx, ry)); return tr(p, x, y, rot)
def mirror(p, cx): q = skia.Path(p); m = skia.Matrix(); m.setScale(-1, 1); m.postTranslate(2 * cx, 0); q.transform(m); return q

# ------------------------------------------------------------------ JAPAN: the pagoda now stands on garden pines, higher, and nothing of it touches the name
def japan(c):
    spline = B.spline
    sun = circ(69, 31, 28); shape(c, sun, RED, (minus(sun, circ(62, 25, 29)), RED_D))
    fuji = spline([(43, 34, 1), (47, 32.5), (51, 34.5), (55, 32), (60, 34.5, 1), (70, 54), (85, 77), (110, 101, 1), (110, 116, 1), (0, 116, 1), (0, 100, 1), (22, 77), (35, 54)])
    fuji = both(fuji, poly((7.5, 0), (104, 0), (104, 103), (7.5, 103)))
    shade = spline([(56, 30, 1), (54, 46), (62, 62), (59, 80), (70, 120, 1), (130, 120, 1), (100, 70, 1), (64, 30, 1)])
    snow = spline([(36, 28, 1), (66, 28, 1), (84, 72, 1), (77, 65), (73, 60, 1), (70, 68), (66.5, 71), (63, 60, 1), (59.5, 65), (55.5, 77), (51.5, 65), (48, 59, 1), (45, 65), (41.5, 69), (38.5, 61, 1), (33, 65), (24, 74, 1)])
    shape(c, fuji, BLUE, (shade, BLUE_D), (snow, WHITE), (both(snow, shade), SNOW_D), (snow, INK, W * .85))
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
    shape(c, pads, TEAL, (tr(pads, 2.5, 7.4), TEAL_D), (curve((82, 86.6), (85.4, 85.7), (88.4, 86.8)), 0x8FE0C2, 1.6), (curve((73.4, 89.8), (75.6, 89), (77.6, 89.4)), 0x8FE0C2, 1.6))
    br = [spline([(7, 95), (10, 80), (17, 65), (24, 46), (30, 33), (29, 24)], False), spline([(12, 73), (22, 69), (32, 71), (37, 67)], False), spline([(23, 50), (14, 42), (10, 34)], False)]
    for b, w in zip(br, (3.4, 2.6, 2.6)): line(c, b, INK, w + W)
    for b, w in zip(br, (3.4, 2.6, 2.6)): line(c, b, 0x8A4B43, w - .9)
    B.bud(c, 28.8, 21, 4.0, -8); B.bud(c, 38.6, 64.4, 3.9, 42); B.blossom(c, 11, 77, 12.2, -14); B.blossom(c, 24.5, 51, 10.6, 22); B.blossom(c, 9.5, 34, 8.6, 5)
    B.lettering(c, 'JAPAN', 3, 107, lambda u: 100 - 3.5 * sin(u), lambda u: 123 + 5.5 * sin(u), CREAM, PINK, wdth=100)

# ------------------------------------------------------------------ GREECE: one hero, a great blue dome against a low sun; column and bougainvillea serve it
def greece(c):
    ol, arch = EC.open_line, EC.archway; SKY, CR_D = EC.SKY, EC.CREAM_D
    sun = circ(32, 37, 23); shape(c, sun, YEL, (minus(sun, circ(27.6, 32.6, 23.6)), YEL_D))
    sea = rnd([(1, 120, 1), (2, 84), (9, 79.5), (56, 78), (102, 80), (110, 85), (111, 120, 1)]); shape(c, sea, SKY, (rnd([(0, 92, 1), (30, 90), (112, 92, 1), (112, 122, 1), (0, 122, 1)]), BLUE))
    x = 67; r = 30.5; y0 = 48                                       # the dome: 61 wide, half as wide again as the old one, twice its area and more
    base = poly((x - 31, 122), (x - 30, 64), (x + 30, 64), (x + 31, 122))
    shape(c, base, WHITE, (poly((x + 7, 50), (120, 50), (120, 124), (x + 8, 124)), SNOW_D), (arch(x - 13, 120, 17, 44), BLUE), (minus(arch(x - 13, 120, 17, 44), tr(arch(x - 13, 120, 17, 44), -4.5, 0)), BLUE_D), (arch(x - 13, 120, 17, 44), INK, 2.0), (ol((x - 13, 78), (x - 13, 120)), INK, 1.5))
    drum = poly((x - 26, 48), (x + 26, 48), (x + 26, 64), (x - 26, 64))
    shape(c, drum, WHITE, (poly((x + 7, 40), (120, 40), (120, 70), (x + 7, 70)), SNOW_D), *[(arch(x + d, 63.4, 6, 10), INK) for d in (-18, -6, 6, 18)])
    shape(c, rrect(x - 33, 61.4, 66, 5.2, 1.8), WHITE, (poly((x + 7, 50), (120, 50), (120, 80), (x + 7, 80)), SNOW_D))
    dome = skia.Path(); dome.moveTo(x - r, y0); dome.arcTo(skia.Rect.MakeLTRB(x - r, y0 - 35, x + r, y0 + 35), 180, 180, False); dome.close()
    line(c, ol((x, 13), (x, 4)), INK, 3.0)
    shape(c, dome, BLUE, (rnd([(x + 3, 6, 1), (x + 12, 20), (x + 16, 34), (x + 15, 50, 1), (120, 50, 1), (110, 0, 1)]), BLUE_D), (ol((x - 22.5, 40), (x - 19, 29.5), (x - 10.5, 21)), 0x9CC6FA, 2.8), (ol((x - 6.4, 19), (x - 4.4, 18.2)), 0x9CC6FA, 2.8))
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
    for lx, ly, a in ((82, 90, -84), (92, 73, -22), (109, 72, 46), (109, 85, 88)): shape(c, tr(lf, lx, ly, a), GRN, (tr(poly((0, 2), (0, -15), (6, -15), (6, 2)), lx, ly, a), GRN_D), w=2.0)
    def floret(x, y, r, rot, col, col_d):                          # three papery petals and a small cream flower, as bougainvillea has
        pet = rnd([(0, .5, 1), (-.62, .1), (-.72, -.5), (-.36, -.92), (0, -1.0), (.36, -.92), (.72, -.5), (.62, .1)]); u = union(*[tr(pet, x, y, rot + 120 * i, r) for i in range(3)])
        shape(c, u, col, *[(tr(curve((0, -.3), (0, -.72)), x, y, rot + 120 * i, r), col_d, 1.6) for i in range(3)])
        for i in range(3): line(c, tr(curve((0, -.30), (0, -.62)), x, y, rot + 60 + 120 * i, r), INK, 1.5)
        fill(c, circ(x, y, r * .21), CREAM)
    P1, P2 = (0xFF7AB8, 0xE0508F), (0xFF9CCB, 0xF26D9F)
    for x, y, r, rot, pc in ((102.5, 76, 10.4, 20, P2), (87.5, 80.5, 10.2, -20, P1), (103, 93, 10.6, 50, P1), (89.5, 96, 10, 0, P2)): floret(x, y, r, rot, *pc)
    B.lettering(c, 'GREECE', 2, 110, lambda u: 104.5 + 2 * u - 2.6 * sin(u), lambda u: 130 + 2 * u + 1.2 * sin(u), WHITE, SKY, wdth=94, gap=2.6)

# ------------------------------------------------------------------ UNITED KINGDOM: the bus is the hero, the clock tower stands behind it
def united_kingdom(c):
    seg = EW.seg; GL = 0xBFE3F7
    cl = union(rrect(6, 24, 46, 12, 6), circ(20, 22, 9), circ(33, 17.5, 11), circ(44.5, 25, 7.4)); shape(c, cl, WHITE, (rrect(0, 29.6, 70, 12, 0), SNOW_D))
    x = 77; c.save(); c.translate(0, -.6)
    line(c, seg((x, -8), (x, -13.5)), INK, 3.2)
    shape(c, poly((x - 13, 15), (x - 8, 3), (x - 3.8, .5), (x, -10), (x + 3.8, .5), (x + 8, 3), (x + 13, 15)), TEAL, (poly((x + 1.7, -13), (x + 22, -13), (x + 22, 22), (x + 4.6, 22)), TEAL_D))
    shape(c, poly((x - 11.5, 40), (x + 11.5, 40), (x + 11.5, 100), (x - 11.5, 100)), YEL, (poly((x + 4, 30), (x + 22, 30), (x + 22, 110), (x + 4, 110)), YEL_D), (seg((x - 4, 44), (x - 4, 110)), INK, 1.5), (seg((x + 4, 44), (x + 4, 110)), INK, 1.5))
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
    B.lettering(c, 'UNITED', 8, 104, EW.arc(94, 3.4), EW.arc(111, 3.4), A, A_D, wdth=104, gap=2.4)
    B.lettering(c, 'KINGDOM', 1, 111, EW.arc(116, 4.0), EW.arc(135.5, 4.0), A, A_D, wdth=86, gap=2.3)

# ------------------------------------------------------------------ COSTA RICA: the red-eyed tree frog (Brazil keeps the toucan)
FROG, FROG_D, FROG_L = 0x9BE04E, 0x5DB43C, 0xEAF7A8
def costa_rica(c):
    c.save(); c.translate(3, 4)                                      # volcano, as it was, a little lower
    pl = union(circ(83, 13, 7.2), circ(93.5, 8.5, 8.6), circ(102.5, 15.5, 6.8), circ(91.5, 19, 7.2)); shape(c, pl, CREAM, (AM.spline([(74, 18, 1), (88, 20.5), (98, 17.5), (112, 12, 1), (112, 28, 1), (76, 28, 1)]), 0xF0CFA0))
    v = AM.spline([(55, 86, 1), (66, 64), (77, 42), (83, 25, 1), (90, 27.5), (97, 25, 1), (102, 44), (104, 66), (105, 86, 1)]); sh = AM.spline([(94, 18, 1), (92, 40), (97, 58), (94, 74), (99, 102, 1), (124, 102, 1), (124, 18, 1)])
    lava = AM.spline([(80, 18, 1), (100, 18, 1), (99.5, 34, 1), (97, 37), (94.5, 34), (92.5, 37), (91.5, 48), (88.5, 51), (86, 46), (85, 37), (82, 40), (78, 37, 1)]); shape(c, v, TEAL, (sh, TEAL_D), (lava, RED), (lava, INK, W * .85)); c.restore()
    AM.monstera(c, 10, 68, 21, -32, GRN, GRN_D); AM.monstera(c, 99, 78, 22, 34, GRN, GRN_D)
    b = curve((3, 97), (28, 93), (68, 94), (104, 89)); line(c, b, INK, 7 + W); line(c, b, AM.WOOD, 7 - W + .6)
    cx = 48; ORG, ORG_D = 0xFF9A3D, 0xE97722
    def pair(p): return (p, mirror(p, cx))
    # folded back legs: the blue-and-yellow flank is what makes this frog this frog
    thigh = rnd([(28, 62), (15, 66), (9.5, 78), (14, 90), (26, 93), (34, 84), (36, 70)])
    for i, p in enumerate(pair(thigh)):
        bars = [curve((17, 88), (21, 80), (29, 76)), curve((23.6, 91.5), (27, 85), (33, 81))]; inn = rnd([(18, 95, 1), (15, 84), (24, 75), (38, 72, 1), (40, 97, 1)])
        shape(c, p, FROG if i == 0 else FROG_D, (inn if i == 0 else mirror(inn, cx), BLUE), *[(q if i == 0 else mirror(q, cx), YEL, 2.8) for q in bars])
    body = rnd([(33, 60), (28, 76), (31, 90), (48, 95), (65, 90), (68, 76), (63, 60)]); shape(c, body, FROG_L, (rnd([(60, 56, 1), (58, 74), (52, 98, 1), (80, 98, 1), (80, 56, 1)]), 0xCFE27A))
    # arms down to the branch, orange hands with round pads
    arm = rnd([(27.5, 64), (24.5, 76), (28, 90), (32, 96), (37.5, 95), (37, 86), (36.5, 76), (39, 68)])
    for i, p in enumerate(pair(arm)): shape(c, p, FROG if i == 0 else FROG_D)
    for i in (0, 1):
        for x1, y1 in ((25.4, 95.6), (32.2, 99.0), (39.2, 97.4)):
            for ww, col in ((3 + W, INK), (3 - .3, ORG if i == 0 else ORG_D)):
                x0, xx = (32.5, x1) if i == 0 else (2 * cx - 32.5, 2 * cx - x1); line(c, curve((x0, 91), (xx, y1)), col, ww); fill(c, circ(xx, y1, 3.0 + (W / 2 if col == INK else -W / 2 + .3)), col)
        x0 = 32.5 if i == 0 else 2 * cx - 32.5; fill(c, circ(x0, 91, 2.6), ORG if i == 0 else ORG_D)
    # head: wide, one line of a smile from side to side
    head = rnd([(48, 33.5), (33, 34.5), (19, 43), (13.5, 54.5), (19, 65), (33, 71.5), (48, 73), (63, 71.5), (77, 65), (82.5, 54.5), (77, 43), (63, 34.5)])
    for s in (-1, 1): shape(c, circ(cx + s * 22.5, 36.5, 14.2), FROG if s < 0 else FROG_D)
    shape(c, head, FROG, (rnd([(66, 28, 1), (71, 44), (68, 58), (58, 76, 1), (96, 76, 1), (96, 28, 1)]), FROG_D), (rnd([(8, 57, 1), (22, 61.6), (48, 64.6), (74, 61.6), (88, 57, 1), (88, 80, 1), (8, 80, 1)]), FROG_L), (rnd([(66, 60, 1), (62, 76, 1), (96, 76, 1), (96, 56, 1), (74, 61.6)]), 0xCFE27A))
    line(c, curve((16.4, 58.2), (22, 61.6), (48, 64.6), (74, 61.6), (79.6, 58.2)), INK, 2.0)
    for s in (-1, 1):
        fill(c, oval(cx + s * 3.6, 47, .95, 1.4, s * 18), INK); fill(c, circ(cx + s * 25, 54.4, 2.7), 0xFF8F9E)
        ex, ey = cx + s * 22.5, 35.6; fill(c, circ(ex, ey, 10.6), INK); fill(c, circ(ex, ey, 9.2), RED); c.save(); c.clipPath(circ(ex, ey, 9.2), skia.ClipOp.kIntersect, True); fill(c, minus(circ(ex, ey, 9.4), circ(ex - 2.2, ey - 2.4, 9.6)), RED_D); c.restore()
        fill(c, oval(ex, ey, 2.7, 7.0), INK); fill(c, circ(ex - 3.6, ey - 3.8, 2.1), WHITE)
    fill(c, poly((14, 114), (98, 114), (96, 136), (16, 136)), INK)
    B.lettering(c, 'COSTA', 3, 109, lambda u: 105 - 3 * sin(u), lambda u: 123.5 - 3 * sin(u), 0xFFE07A, 0xFF9A3D, wdth=108, gap=2.4)
    B.lettering(c, 'RICA', 14, 98, lambda u: 128.5 - 3 * sin(u), lambda u: 147 - 3 * sin(u), 0xFFE07A, 0xFF9A3D, wdth=112, gap=2.4)
