"""Store 1, proposed: the globe has grown out of the phone. The lit ball stands in front of the screen, wider than the picture; above it the counts, under it the tab bar. The phone's
screen is the app's own Map (ground, counts, bar), only without the small ball and the wheel button that the large one would cover."""
from p_store_lib import *
from q_store_common import *
import q_store_common as QS, json
from u_kit import chrome, counts_row, GROUND
from kit.chrome import status_bar, home_indicator
import q_globe as G
QS.BIG = '/tmp/store/st_%s.png'; QS.SEAM = ('mexico', 432, 824, 156, -9)
def screen():
    s = Screen(); s.c.clear(GROUND); s.changed(); counts_row(s); chrome(s, 0); status_bar(s); home_indicator(s); s.changed(); return s.snapshot()
def as_image(a): return skia.Image.fromarray(np.ascontiguousarray(a), skia.kRGBA_8888_ColorType, skia.kUnpremul_AlphaType).withDefaultMipmaps()
def globe(s, cx, cy, R):
    a = np.asarray(Image.open('/tmp/store/ball.png').convert('RGBA')); im = as_image(a); z = 2 * R * a.shape[0] / 1500; c = s.c
    x, y, w = PH; h = w * 874 / 402; slab = rrect(x - BEZ, y - BEZ, w + 2 * BEZ, h + 2 * BEZ, 52 * w / 402 + BEZ)
    for op, col, k in ((skia.ClipOp.kDifference, 0xFF2A1400, 1.), (skia.ClipOp.kIntersect, 0xFF000000, 1.4)):      # warm on the yellow, black on the phone
        c.save(); c.clipPath(slab, op, True); c.drawCircle(cx + 6, cy + 30, R * .985, paint(col, .42 * k, blur=26)); c.drawCircle(cx + 2, cy + 9, R, paint(col, .38 * k, blur=8)); c.restore()
    c.drawImageRect(im, skia.Rect.MakeXYWH(cx - z / 2, cy - z / 2, z, z), skia.SamplingOptions(skia.CubicResampler.Mitchell()))
    p = skia.Path(); p.addCircle(cx, cy, R); c.save(); c.clipPath(p, True); c.drawCircle(cx + 4, cy + 4, R + 3, paint(0xFFA9D4FF, .55, stroke=5, blur=2.2)); c.restore(); s.changed()      # the lamp on its upper left edge
    for u, v, n in sorted(json.load(open('/tmp/store/marks.json')), key=lambda t: t[1]):
        x, y = cx + u * R, cy + v * R; s.c.save(); s.c.translate(x, y); s.c.scale(Z, Z); G.drop(s, 0, 0, n); s.c.restore()
    s.changed()
Z = 1.32
if __name__ == '__main__':
    s = page(COL['EU'], ('Everywhere', "you\u2019ve been.")); phone(s, as_image(screen())); globe(s, 215, 566, 246)
    seam(s, 1); s.changed(); s.save(OUT9 + 'after-store-1.png'); ba_sheet(NOW + 'app-store/01-everywhere-youve-been.png', OUT9 + 'after-store-1.png', 'ba-store-1.png')
