"""0: the Passport tab as you arrive with a sticker waiting. The plain cobalt cover; a corner of backing paper sticks out of the closed pages."""
from t_passport_tab_common import *
import p4_00_cover as V
from p4_00_cover import sweep, cover_shape, set_line, dark, WORDS as WHITE_W, HINT as GREY_H, SINCE, SPINE
def slip(s, x, y, w, h, tilt):
    """The striped paper, tucked between the pages; only its foot shows. Its lower right corner has curled."""
    c = s.c; c.save(); c.translate(x, y); c.rotate(tilt); q = rrect(-w / 2, -h, w, h, 3)
    fx, fy, ang = w / 2 - 15, -9, 47; F = skia.Matrix().setRotate(ang).postTranslate(fx, fy); inv = skia.Matrix(); F.invert(inv); B = 400
    half = skia.Path(); half.addRect(skia.Rect.MakeLTRB(-B, -B, 0, B)); half.transform(F); flat = skia.Op(q, half, skia.PathOp.kIntersect_PathOp); far = skia.Path(); far.addRect(skia.Rect.MakeLTRB(0, -B, B, B)); far.transform(F)
    shadow(s, flat, dy=5, blur=7, alpha=.6); c.drawPath(flat, paint(BACK)); c.save(); c.clipPath(flat, True)
    for i in range(-3, 9): c.drawLine(-w / 2 + i * 30 - 30, 0, -w / 2 + i * 30 + 40, -h, paint(0xFFCBD8E6, stroke=10))
    c.restore(); mir = skia.Matrix(); mir.preConcat(F); mir.preScale(-.8, 1); mir.preConcat(inv); flap = skia.Op(q, far, skia.PathOp.kIntersect_PathOp); flap.transform(mir)
    c.save(); c.clipPath(flat, True); shadow(s, flap, dy=1, blur=3, alpha=.4); c.restore(); c.save(); c.clipPath(flap, True); c.concat(F)
    c.drawRect(skia.Rect.MakeLTRB(-40, -B, 1, B), skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(-20, 0), skia.Point(0, 0)], [0xFFFFFFFF, 0xFFF3EEE2, 0xFFCFC8B8, 0xFFB9B2A2], [0, .4, .8, 1]))); c.restore(); c.restore()
def booklet6(s, x, y, col):
    """p4_00_cover.booklet with the slip laid in between the pages and the front board."""
    c = s.c; W, H, D, RO = V.W, V.H, V.D, V.RO; front = cover_shape(x, y); hull = sweep(front, D); c.drawPath(hull, paint(dark(col, .46)))
    leaf = rrect(x + 5, y + .7, W - 5.7, H - 1.4, (2, RO, RO, 3)); edge = T.mix(CREAM, INK, .34); L_ = ((7.0, CREAM), (5.35, edge), (4.85, CREAM), (3.2, edge), (2.7, CREAM))
    for t, k in L_[:3]: c.drawPath(sweep(leaf, t), paint(k))
    slip(s, x + 296, y + H + 28, 100, 120, -6)
    for t, k in L_[3:]: c.drawPath(sweep(leaf, t), paint(k))
    c.drawPath(sweep(front, 1.15), paint(dark(col, .46))); c.drawPath(front, paint(col)); c.save(); c.clipPath(front, True)
    c.drawRect(skia.Rect.MakeXYWH(x, y, SPINE, H), paint(dark(col, .20))); c.drawRect(skia.Rect.MakeXYWH(x + SPINE - 1, y, 1, H), paint(dark(col, .50))); c.drawRect(skia.Rect.MakeXYWH(x + SPINE, y, 2 / 3, H), paint(T.mix(col, WHITE, .045))); c.restore()
    i = 11; c.drawPath(rrect(x + SPINE + i, y + i, W - SPINE - 2 * i, H - 2 * i, RO - 6), paint(T.mix(col, WHITE, .24), stroke=1.33))
if __name__ == '__main__':
    V.W, V.H, V.D = 366, 521, 9.; W, H, D = V.W, V.H, V.D; k = W / 360; s = Screen(bg=GROUND); c = s.c; x = round((402 - W - D) / 2 * 3) / 3; y = 114      # every number below is p5_00_cover's
    under = sweep(cover_shape(x, y), D); c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(15, 15), ColorFilter=skia.ColorFilters.Blend(T.rgba(T.BLACK, .85), skia.BlendMode.kSrcIn)))
    c.save(); c.translate(3, 17); c.drawPath(under, paint(WHITE)); c.restore(); c.restore(); booklet6(s, x, y, COVER)
    x0, x1 = x + SPINE + 11, x + W - 11; top, bot = y + 11, y + H - 11; cx = (x0 + x1) / 2; air = 40 * k; mw = (x1 - x0) - 2 * 27 * k
    q = V.line_path('PASSPORT', 100, 122.5, 800, .045).computeTightBounds(); z = 100 * mw / q.width(); a = set_line(s, 'PASSPORT', cx, top + air + z * CAP, z, 122.5, 800, .045, WHITE_W)
    l2 = bot - air; set_line(s, f'TRAVELER SINCE {SINCE}', cx, l2, 13 * k, 112.5, 650, .14, WHITE_W); b1 = set_line(s, 'SKYLER', cx, l2 - 13 * k * CAP - 15 * k, 29 * k, 117.5, 780, .18, WHITE_W); globe4(s, cx, (a.bottom() + b1.top()) / 2, 114 * k, COVER, 4.2 * k)
    s.changed(); e = y + H + D; put(s, 'Tap to open', 201, e + 39, font(15, 100, 650), GREY_H, 'c'); f = font(16, 104, 750); w = ink_bounds('1 new sticker', f).width(); X0 = 201 - (w + 15) / 2
    b = e + 65; c.drawCircle(X0 + 4, b - 16 * CAP / 2, 4.2, paint(PINK)); put(s, '1 new sticker', X0 + 15, b, f, WHITE); ratio('hint', GREY_H, GROUND); ratio('new', WHITE, GROUND); end6(s, '00-a-sticker-is-waiting.png', dot=2)
