"""1: the cover at rest. Cobalt board, gold foil, the emblem. The same outer rectangle as the open book, so it opens in place."""
from w_passport_common import *
import p4_00_cover as V
from p4_00_cover import sweep, cover_shape, line_path, dark, SINCE, SPINE
V.W, V.H, V.D = 374, 584, 9.
W, H, D = V.W, V.H, V.D; x, y = OUTER[0], OUTER[1]
FOIL = [0xFFF3DDA6, 0xFFFFF6DC, 0xFFE9C678, 0xFFFBE9BC, 0xFFDDB45E, 0xFFFFF3D0, 0xFFE6C47C]; STOPS = [0, .2, .38, .52, .7, .84, 1]
def foil(): return skia.GradientShader.MakeLinear([skia.Point(x, y + 40), skia.Point(x + W, y + H - 60)], FOIL, STOPS)
def pressed(s, p, stroke=None):
    """Foil pressed into the board: a dark lip above, a light one below, then the metal."""
    c = s.c
    def q(col=None, sh=None, a=1.):
        k = paint(col or WHITE, a) if sh is None else skia.Paint(AntiAlias=True, Shader=sh)
        if stroke: k.setStyle(skia.Paint.kStroke_Style); k.setStrokeWidth(stroke)
        return k
    c.save(); c.translate(0, -.8); c.drawPath(p, q(0xFF0B1150, a=.75)); c.restore(); c.save(); c.translate(0, .9); c.drawPath(p, q(0xFF8FA0FF, a=.55)); c.restore(); c.drawPath(p, q(sh=foil()))
def words(s, t, cx, yy, size, wd, wt, track): q = line_path(t, size, wd, wt, track); b = q.computeTightBounds(); q.offset(cx - b.centerX(), yy); pressed(s, q); return q.computeTightBounds()

s = Screen(bg=GROUND); c = s.c; front = cover_shape(x, y); under = sweep(front, D)
c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(15, 15), ColorFilter=skia.ColorFilters.Blend(T.rgba(T.BLACK, .85), skia.BlendMode.kSrcIn))); c.save(); c.translate(3, 14); c.drawPath(under, paint(WHITE)); c.restore(); c.restore()
V.booklet(s, x, y, COVER, 'none')
c.save(); c.clipPath(front, True)                                              # the board: plain cobalt, one soft light from the upper left
c.drawRect(skia.Rect.MakeXYWH(x, y, W, H), skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(x + 120, y + 90), 560, [0x24FFFFFF, 0x0AFFFFFF, 0x00000000, 0x2A060A3A], [0, .35, .6, 1])))
c.drawPath(front, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=1.6, Shader=skia.GradientShader.MakeLinear([skia.Point(x, y), skia.Point(x + 60, y + H)], [0x80FFFFFF, 0x18FFFFFF, 0x00000000], [0, .3, 1])))      # the turned edge catches light
c.restore()
i = 12; fx0, fx1, top, bot = x + SPINE + i, x + W - i, y + i, y + H - i; cx = (fx0 + fx1) / 2
pressed(s, rrect(fx0, top, fx1 - fx0, bot - top, 9), 1.4); pressed(s, rrect(fx0 + 4.5, top + 4.5, fx1 - fx0 - 9, bot - top - 9, 5.5), .7)
mw = fx1 - fx0 - 56; q = line_path('PASSPORT', 100, 122.5, 800, .045).computeTightBounds(); z = 100 * mw / q.width()
a = words(s, 'PASSPORT', cx, top + 46 + z * CAP, z, 122.5, 800, .045)
l2 = bot - 44; b2 = words(s, f'TRAVELER SINCE {SINCE}', cx, l2, 13.5, 112.5, 650, .14); b1 = words(s, 'SKYLER', cx, l2 - 10 - 18, 30, 117.5, 780, .18)
r = 116; gy = (a.bottom() + b1.top()) / 2
c.drawCircle(cx, gy, r + 1, paint(COVER)); globe4(s, cx, gy, r, COVER, 4.2); s.changed()                                    # the emblem: enamel belts, then foil round and over them
c.save(); cp = skia.Path(); cp.addCircle(cx, gy, r); c.clipPath(cp, True)
c.drawRect(skia.Rect.MakeLTRB(cx - r, gy - r, cx + r, gy + r), skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(cx - 44, gy - 56), 220, [0x30FFFFFF, 0x0CFFFFFF, 0x00000000, 0x18080B3A], [0, .3, .55, 1]))); c.restore()
ring = skia.Path(); ring.addCircle(cx, gy, r + 6.5); pressed(s, ring, 2.2)
s.changed(); say(s, 'Tap to open', cx, 745, 'caption', TEXT_2, 'center')
print('title', z, 'ring to words', gy - r - 7.6 - a.bottom(), b1.top() - gy - r - 7.6, 'cx', cx); end7(s, '01-cover.png', cover=False)
