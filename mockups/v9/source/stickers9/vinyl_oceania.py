"""Real vinyl set, group oceania: Australia.

Ink weight, lettering, die-cut, laminate, edge and shadow are style_b's own code; the eased lettering
weight for a long name is vinyl_europe_central's. draw(canvas, country, cx, cy, size) as in style_b.
"""
import os, sys
import skia
sys.path.insert(0, '/home/user/v2/stickers9')
import style_b as B
from style_b import INK, CREAM, YEL, YEL_D, W, circ, union, tr, fill, line, shape
from vinyl_europe_central import lettering, arc_top

COUNTRIES = ['australia']
OUT = '/home/user/v2/out/v9/v3/vinyl'
WHITE = 0xFFFFFF
FUR, FUR_D, FUR_L = 0xE39A52, 0xBF7038, 0xFFE3B8
ROCK, ROCK_D, ROCK_L = 0xEE5A36, 0xC23C2E, 0xFF8A57
GUM, GUM_D = 0x34B98A, 0x1B8467
CORAL, BLOOM, BLOOM_D = 0xFF6A5A, 0xFF7AB8, 0xE0468C


def spline(pts, closed=True):
    return B.spline(pts, closed, 0.30)


def arc(*pts):
    return spline(pts, False)


def cut(a, b):
    return skia.Op(a, b, skia.PathOp.kDifference_PathOp)


def oval(x, y, rx, ry, rot=0):
    p = skia.Path()
    p.addOval(skia.Rect.MakeLTRB(-rx, -ry, rx, ry))
    return tr(p, x, y, rot)


def gum_leaf(c, x, y, l, w, rot, flip=1):
    """A sickle-shaped eucalyptus leaf hanging from (x, y)."""
    leaf = spline([(0, 0, 1), (l * .28, -w * .62), (l * .66, -w * .42), (l, w * .75, 1), (l * .62, w * .66), (l * .25, w * .42)])
    rib = arc((0, 0), (l * .34, -w * .06), (l * .66, w * .13), (l * .84, w * .42))
    low = spline([(0, 0, 1), (l * .34, -w * .06), (l * .66, w * .13), (l, w * .75, 1), (l * .6, w * 2, 1), (0, w * 2, 1)])
    f = lambda p: tr(skia.Path(p), x, y, rot, 1, 1) if flip > 0 else tr(tr(p, 0, 0, 0, 1, -1), x, y, -rot)
    shape(c, f(leaf), GUM, (f(low), GUM_D), (f(rib), INK, 1.3))


def bloom(c, x, y, r, rot):
    """Gum blossom: a fringe of stamens round a cream eye."""
    n = 10
    fringe = union(circ(x, y, r * .82), *[tr(oval(0, -r * .78, r * .24, r * .3), x, y, rot + 360 / n * i) for i in range(n)])
    shape(c, fringe, BLOOM, *[(tr(arc((0, -r * .5), (0, -r * .86)), x, y, rot + 360 / n * i), BLOOM_D, 1.3) for i in range(n)])
    fill(c, circ(x, y, r * .36), YEL)


def australia(c):
    # sun behind the rock
    sun = circ(87, 30, 24)
    shape(c, sun, YEL, (cut(sun, circ(81, 25, 25)), YEL_D))
    # the monolith: long, flat-topped, fluted
    rock = spline([(1, 122, 1), (2, 100), (5, 82), (11, 67), (21, 59.5), (40, 57), (64, 56), (86, 54), (99, 56), (106, 64), (110, 80), (113, 100), (113, 122, 1)])
    sh = spline([(96, 46, 1), (97, 62), (92, 78), (97, 96), (96, 122, 1), (130, 122, 1), (130, 46, 1)])
    shape(c, rock, ROCK, (sh, ROCK_D), (arc((60, 61.6), (76, 60.4), (91, 60)), ROCK_L, 2.2), (arc((10, 75), (15, 67.5), (23, 64)), ROCK_L, 2.2),
          *[(arc(*q), ROCK_D, 2.2) for q in (((75, 67), (73.6, 77), (75, 88)), ((84, 66), (82.6, 74), (84, 82)), ((13, 78), (11.4, 84)))])
    c.save(); c.translate(0, -5)
    # kangaroo: far foot and far arm, then the body with its tail
    far = spline([(44, 95, 1), (60, 93.5), (76, 95.5), (80, 99.5), (74, 102.5), (46, 103, 1)])
    shape(c, far, FUR_D)
    farm = spline([(62, 47), (70, 52), (77, 51.5), (80.5, 54), (78, 57.5), (70, 58.5), (61, 55)])
    shape(c, farm, FUR_D)
    body = spline([(50, 25), (45, 37), (33, 49), (23, 63), (17, 78), (8, 87), (-3, 88.5, 1), (0, 96), (14, 99.5), (30, 98),
                   (50, 95), (62, 82), (66.5, 66), (67, 50), (65, 38), (66, 28), (58, 20)])
    belly = spline([(63, 34, 1), (59, 44), (61, 56), (56, 70), (52, 86, 1), (90, 96, 1), (90, 34, 1)])
    under = spline([(-8, 93, 1), (6, 93.5), (17, 90), (26, 80, 1), (34, 110, 1), (-8, 110, 1)])
    shape(c, body, FUR, (under, FUR_D), (belly, FUR_L))
    # haunch and long foot
    foot = spline([(26, 95), (36, 92), (52, 95.5), (66, 96), (70.5, 100), (66, 104), (40, 104.5), (28, 103)])
    shape(c, foot, FUR, (spline([(20, 100.5, 1), (45, 101), (80, 100, 1), (80, 110, 1), (20, 110, 1)]), FUR_D))
    haunch = spline([(38, 60), (26, 68), (22, 82), (27, 95), (36, 98.5), (43, 93), (55, 88), (58.5, 76), (52, 64)])
    shape(c, haunch, FUR, (spline([(20, 88, 1), (32, 91), (44, 86), (54, 76), (56, 62, 1), (72, 62, 1), (66, 104, 1), (20, 104, 1)]), FUR_D))
    # near arm
    arm = spline([(50, 42), (47.5, 50), (52, 59), (60, 64), (68, 65.5), (72.5, 63.5), (71, 59.5), (63.5, 56.5), (59, 50), (57, 43)])
    fill(c, arm, FUR)
    line(c, arc((50.6, 45), (48.6, 52), (52, 59), (60, 64), (68, 65.5), (72.5, 63.5), (71, 59.5), (63.5, 56.5), (59.5, 51), (58, 45.5)))
    # ears, head
    for ex, ey, r, col in ((63, 15, 24, FUR_D), (54, 15, -14, FUR)):
        ear = tr(spline([(-4.2, 3, 1), (-5.6, -7), (0, -18, 1), (5.4, -7), (4.0, 3, 1)]), ex, ey, r)
        shape(c, ear, col, (tr(spline([(-1.6, 3, 1), (-2.4, -5.5), (0.2, -12.5, 1), (2.8, -5.5), (2.0, 3, 1)]), ex, ey, r), 0xFF9FB4))
    head = spline([(49, 24), (52, 15), (60, 11.5), (68, 14.5), (75, 21), (83, 25.5), (86, 30.5), (82.5, 35.5), (73, 37), (62, 37.5), (52, 34)])
    jaw = spline([(46, 34, 1), (58, 33.5), (67, 28.5), (77, 28.5), (90, 31, 1), (90, 46, 1), (46, 46, 1)])
    shape(c, head, FUR, (jaw, FUR_L))
    fill(c, spline([(79.5, 23.4), (84, 24.6), (87, 28.6), (84.6, 30.6), (80.6, 28.4)]), INK)
    line(c, arc((82, 32), (77.5, 33.6), (72.5, 32)), INK, 1.6)
    fill(c, oval(65.4, 22.4, 2.6, 3.0), INK); fill(c, circ(64.7, 21.2, .95), WHITE)
    fill(c, circ(64, 30.4, 2.4), 0xFF9FB4)
    c.restore()
    # eucalyptus sprig with a gum blossom
    st = arc((96, 112), (97, 98), (101, 87), (108, 78))
    line(c, st, INK, 2.6 + W); line(c, st, 0x8A4B43, 1.8)
    gum_leaf(c, 108, 78, 21, 7.5, -98)
    gum_leaf(c, 102, 85, 21, 8, -128)
    gum_leaf(c, 98, 95, 21, 8, -158)
    bloom(c, 107, 93, 8.6, 38)
    lettering(c, 'AUSTRALIA', -3, 115, lambda u: 106 - 3.6 * arc_top(u), lambda u: 131 + 1.5 * arc_top(u),
              CREAM, BLOOM, wdth=76, gap=2.4, wght=780)


B.ART.update({'australia': (australia, 1.5)})


def draw(canvas, country, cx, cy, size):
    B.draw(canvas, country, cx, cy, size)


if __name__ == '__main__':
    import vinyl
    vinyl._MOD.setdefault('australia', sys.modules[__name__])      # until vinyl.py lists this group itself
    os.makedirs(OUT, exist_ok=True)
    surf = skia.Surface(1206, 540)
    c = surf.getCanvas()
    c.clear(skia.Color(*B.GROUND)); c.scale(3, 3)
    for k, x in (('japan', 70), ('australia', 201), ('peru', 332)):
        vinyl.draw(c, k, x, 90, 112)
    surf.makeImageSnapshot().save(f'{OUT}/proof-oceania.png', skia.kPNG)
    B._page(900, 900, 6, [('australia', 75, 74, 114)], f'{OUT}/large-australia.png')
    b = B._bounds('australia')
    print('height at 112 wide: %.1f' % (112 * (b[3] - b[2]) / (b[1] - b[0])))
