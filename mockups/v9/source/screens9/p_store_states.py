"""Loose state stickers in the country stickers' own vinyl (stickers2/style_b: art, cut line, edge, sheen, shadow) with the same two-tone lettering. draw(canvas, 'texas'|'california', cx, cy, size)"""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
import style_b as B, numpy as np, skia, math
from q_store_5b import smooth, S
CORAL, CORAL_D, CORAL_L, SUN, CREAM = 0xFF6A5A, 0xE94C44, 0xFF8878, 0xFFC53D, 0xFFF3DB
arch = lambda y, a: (lambda u: y - a * np.sin(np.pi * np.clip(u, 0, 1)))
def outline(code, box, close=4.0):
    """The state fitted in a box of the art's own units, its corners rounded by the knife."""
    R = S.rings(code, 1.0, tol=.6, least=60); big = max(R, key=S.area); a, b = big.min(0), big.max(0); x0, y0, x1, y1 = box; k = min((x1 - x0) / (b[0] - a[0]), (y1 - y0) / (b[1] - a[1])); m = (a + b) / 2; n = np.array([(x0 + x1) / 2, (y0 + y1) / 2])
    return smooth(S.path_of([(r - m) * k * 3 + (0, 0) for r in R if S.area(r) * k * k > 60]), q=2, close=close, sig=1.6 if code == 'TX' else 2.2), k, n
def shape_of(code, box):
    p, k, n = outline(code, box); return B.tr(p, float(n[0]), float(n[1]), 0, 1 / 3)
def star(x, y, r, rot=0): return B.poly(*[(x + r * (1 if i % 2 == 0 else .44) * math.sin(math.radians(36 * i + rot)), y - r * (1 if i % 2 == 0 else .44) * math.cos(math.radians(36 * i + rot))) for i in range(10)])
def soft(p, r):
    q = skia.Path(); skia.Paint(PathEffect=skia.CornerPathEffect.Make(r)).getFillPath(p, q); return q
def texas(c):
    p = shape_of('TX', (1, 6, 111, 118)); shade = B.spline([(-10, 84, 1), (20, 74), (52, 86), (84, 78), (124, 84, 1), (124, 150, 1), (-10, 150, 1)])
    B.shape(c, p, CORAL, (shade, CORAL_D)); B.shape(c, soft(star(66.5, 50, 14.5, 2), 2.2), CREAM)
    B.lettering(c, 'TEXAS', 3, 109, arch(73, 3.5), arch(102, 3.5), CREAM, SUN, wdth=104, gap=2.8)
def california(c):
    p = shape_of('CA', (8, -6, 104, 134)); shade = B.spline([(-10, 60, 1), (30, 52), (50, 64), (84, 88), (124, 92, 1), (124, 170, 1), (-10, 170, 1)])
    B.shape(c, p, CORAL, (shade, CORAL_D)); B.lettering(c, 'CALIFORNIA', 0, 112, arch(80, 3), arch(103, 3), CREAM, SUN, wdth=78, gap=2.2)
B.ART['texas'] = (texas, 3); B.ART['california'] = (california, -4)
draw = B.draw
if __name__ == '__main__':
    s = skia.Surface(1500, 760); c = s.getCanvas(); c.clear(0xFFFF9A3D); c.scale(3, 3); draw(c, 'texas', 125, 126, 210); draw(c, 'california', 375, 126, 170); s.makeImageSnapshot().save('/tmp/store/z.png', skia.kPNG)
