"""Store 1: Everywhere you've been. The globe has grown out of the phone: the app's own lit ball, wider than the picture, its counts above it and the tab bar under it. The phone's screen is the
app's Map drawn by its own code (ground, lit air, counts, wheel, bar); only the small ball is left out, because the large one stands in its place. Mexico lies across the seam into picture 2.
The ball and its markers come from q_store_ball.py. flock /tmp/globe.lock python3 screens9/q_store_1.py"""
import q_store_ball as SB
import q_globe as G
from q_store_common import *
BX, BY, BR = 215, 569, 246                                   # the ball on the picture; its markers are Z times their size on the screen
Z = 1.32


def as_image(a): return skia.Image.fromarray(np.ascontiguousarray(a), skia.kRGBA_8888_ColorType, skia.kUnpremul_AlphaType).withDefaultMipmaps()


def screen():
    """The Map without its ball, its navy air lit round the large one."""
    z = PH[2] / 402; s = Screen(); g = G.Globe(1206, 2622, cx=(BX - PH[0]) / z * 3, cy=(BY - PH[1]) / z * 3, radius=BR / z * 3, lat0=35, lon0=-51); K = {**G.LOOK}
    air = np.clip(g.sky(K), 0, 255); g0 = np.float32([11, 12, 14]); s.blit(np.clip(255 - (255 - g0) * (1 - air / 255) + .5, 0, 255).astype(np.uint8), 0, 0); s.changed()
    counts_row(s); G.wheel_button(s); chrome(s, 0); status_bar(s); home_indicator(s); s.changed(); return s.snapshot()


def globe(s, cx=BX, cy=BY, R=BR):
    a, marks = SB.lone_ball(); im = as_image(a); z = 2 * R * a.shape[0] / SB.SIZE; c = s.c
    x, y, w = PH; h = w * 874 / 402; slab = rrect(x - BEZ, y - BEZ, w + 2 * BEZ, h + 2 * BEZ, 52 * w / 402 + BEZ)
    for op, col, k in ((skia.ClipOp.kDifference, 0xFF2A1400, 1.), (skia.ClipOp.kIntersect, 0xFF000000, 1.4)):      # its shadow: warm on the yellow, black on the phone
        c.save(); c.clipPath(slab, op, True); c.drawCircle(cx + 6, cy + 30, R * .985, paint(col, .42 * k, blur=26)); c.drawCircle(cx + 2, cy + 9, R, paint(col, .38 * k, blur=8)); c.restore()
    c.drawImageRect(im, skia.Rect.MakeXYWH(cx - z / 2, cy - z / 2, z, z), skia.SamplingOptions(skia.CubicResampler.Mitchell()))
    p = skia.Path(); p.addCircle(cx, cy, R); c.save(); c.clipPath(p, True); c.drawCircle(cx + 4, cy + 4, R + 3, paint(0xFFA9D4FF, .55, stroke=5, blur=2.2)); c.restore(); s.changed()      # the lamp on its upper left edge
    for u, v, n in sorted(marks, key=lambda t: t[1]):
        s.c.save(); s.c.translate(cx + u * R, cy + v * R); s.c.scale(Z, Z); G.drop(s, 0, 0, n); s.c.restore()
    s.changed()


if __name__ == '__main__':
    s = page(COL['EU'], ('Everywhere', "you\u2019ve been.")); phone(s, as_image(screen())); globe(s); seam(s, 1); done(s, '01-everywhere-youve-been.png')
