"""The closed passport (v9), as one function. Gold lit by one lamp from the upper left, fine book cloth on the cobalt. Everything else as before.

    from q_passport_common import *          # brings cover(), end8(), say(), LINE_Y ...
    s = cover()                              # navy ground, the book, the round name-and-settings button. Then your own words under the book, then end8(...)
    s = cover(booklet=f)                     # f(s, x, y, colour, frame) draws the book's body instead (a sticker looking out of its pages: stick-it-in/00)
    s = cover(person=False)                  # without the round button"""
from q_passport_common import *
from x_shared import person_button
import p4_00_cover as V
from p4_00_cover import cover_shape, line_path, SINCE, SPINE
V.W, V.H, V.D = 373, 584, 9.
_hull = V.sweep
def swept(p, t):
    """As sweep(), and straight down as well, so the lower left corner of the pages and the back board is round like the other three."""
    q = skia.Path(p); q.offset(0, t); m = skia.Path(p); m.offset(0, t / 2); r = _hull(p, t)
    for a in (m, q): r = skia.Op(r, a, skia.PathOp.kUnion_PathOp)
    return r
V.sweep = swept
W, H, D = V.W, V.H, V.D; x, y = OUTER[0], OUTER[1]
GOLD, GOLD_AT = [0xFFFFF8E2, 0xFFFCEBBE, 0xFFF6D893, 0xFFEBC570, 0xFFE2B65C], [0, .20, .46, .74, 1]
def gold(x0=x + 40, y0=y + 20, reach=370):
    """One lamp for every bit of gold: the tone only ever falls, away from it, across and down."""
    return skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x0 + reach, y0 + reach)], GOLD, GOLD_AT)
def pressed(s, p, stroke=None, sh=None):
    """Foil pressed into the board: a dark lip above, a light one below, then the metal."""
    c = s.c
    def q(col=None, sh=None, a=1.):
        k = paint(col or WHITE, a) if sh is None else skia.Paint(AntiAlias=True, Shader=sh)
        if stroke: k.setStyle(skia.Paint.kStroke_Style); k.setStrokeWidth(stroke)
        return k
    c.save(); c.translate(0, -.8); c.drawPath(p, q(0xFF0B1150, a=.75)); c.restore(); c.save(); c.translate(0, .9); c.drawPath(p, q(0xFF8FA0FF, a=.55)); c.restore(); c.drawPath(p, q(sh=sh or gold()))
def _words(s, t, cx, yy, size, wd, wt, track): q = line_path(t, size, wd, wt, track); b = q.computeTightBounds(); q.offset(cx - b.centerX(), yy); pressed(s, q); return q.computeTightBounds()

def cover(booklet=None, person=True):
    draw = booklet or V.booklet; draw.__globals__['sweep'] = swept; s = Screen(bg=GROUND8); navy_ground(s); c = s.c; front = cover_shape(x, y); under = swept(front, D)
    c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(15, 15), ColorFilter=skia.ColorFilters.Blend(T.rgba(NAVY_SHADE, .78), skia.BlendMode.kSrcIn))); c.save(); c.translate(3, 14); c.drawPath(under, paint(WHITE)); c.restore(); c.restore()
    draw(s, x, y, COVER, 'none'); c.save(); c.clipPath(front, True)                 # the board: cobalt cloth, one soft light from the upper left
    c.drawRect(skia.Rect.MakeXYWH(x, y, W, H), skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(x + 120, y + 90), 560, [0x24FFFFFF, 0x0AFFFFFF, 0x00000000, 0x2A060A3A], [0, .35, .6, 1])))
    cloth(s, front, .17)
    c.drawPath(front, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=1.6, Shader=skia.GradientShader.MakeLinear([skia.Point(x, y), skia.Point(x + 60, y + H)], [0x80FFFFFF, 0x18FFFFFF, 0x00000000], [0, .3, 1])))      # the turned edge catches light
    c.restore(); i = 12; fx0, fx1, top, bot = x + SPINE + i, x + W - i, y + i, y + H - i; cx = (fx0 + fx1) / 2
    pressed(s, rrect(fx0, top, fx1 - fx0, bot - top, 9), 1.4); pressed(s, rrect(fx0 + 4.5, top + 4.5, fx1 - fx0 - 9, bot - top - 9, 5.5), .7)
    q = line_path('PASSPORT', 100, 122.5, 800, .045).computeTightBounds(); z = 100 * (fx1 - fx0 - 56) / q.width(); a = _words(s, 'PASSPORT', cx, top + 46 + z * CAP, z, 122.5, 800, .045)
    l2 = bot - 44; _words(s, f'TRAVELER SINCE {SINCE}', cx, l2, 13.5, 112.5, 650, .14); b1 = _words(s, 'SKYLER', cx, l2 - 10 - 18, 30, 117.5, 780, .18)
    r = 116; gy = (a.bottom() + b1.top()) / 2; c.drawCircle(cx, gy, r + 1, paint(COVER)); globe4(s, cx, gy, r, COVER, 4.2); s.changed()      # the emblem: enamel belts, then gold round them
    c.save(); cp = skia.Path(); cp.addCircle(cx, gy, r); c.clipPath(cp, True)
    c.drawRect(skia.Rect.MakeLTRB(cx - r, gy - r, cx + r, gy + r), skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(cx - 44, gy - 56), 220, [0x30FFFFFF, 0x0CFFFFFF, 0x00000000, 0x18080B3A], [0, .3, .55, 1]))); c.restore()
    ring = skia.Path(); ring.addCircle(cx, gy, r + 6.5); pressed(s, ring, 2.2); s.changed()
    if person: person_button(s, 364, 84); s.changed()              # name and settings: outside the book, level with "Cover" on the open pages
    return s
