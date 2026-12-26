"""3: stuck, a little crooked. The space is filled, the dot is gone."""
from y_stick_it_in_common import *
def landed(A, by=-5): return [[k, x, y, w, t + by] if k == 'australia' else [k, x, y, w, t] for k, x, y, w, t in A]
def tag(s, cx=312, cy=196, lines=('First time', 'in Oceania'), tilt=-4):
    """A small vinyl label of the same make as the stickers: white cut edge, thin shadow, one band of light."""
    c = s.c; w = max(wide(q, 'caption', True) for q in lines) + 20; box = rrect(-w / 2 - 3.5, -24.5, w + 7, 49, 14)
    for dy, b, al in ((1.4, 1.5, .42), (2.6, 4, .20)): c.save(); c.translate(cx, cy + dy); c.rotate(tilt); c.drawPath(box, skia.Paint(AntiAlias=True, Color=T.rgba(T.BLACK, al), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, b))); c.restore()
    c.save(); c.translate(cx, cy); c.rotate(tilt); c.drawPath(box, paint(WHITE)); c.drawPath(rrect(-w / 2, -21, w, 42, 11), paint(PINK)); c.save(); c.clipPath(box, True)
    for a, b, al in ((-w * .34, -w * .20, .20), (-w * .14, -w * .10, .15)): p = skia.Path(); p.addPoly([skia.Point(a + 12, -26), skia.Point(b + 12, -26), skia.Point(b - 14, 26), skia.Point(a - 14, 26)], True); c.drawPath(p, paint(WHITE, al))
    c.restore(); s.changed()
    for i, q in enumerate(lines): say(s, q, 0, -3.6 + 17 * i, 'caption', INK, 'center', strong=True)
    c.restore(); s.changed()
if __name__ == '__main__':
    A = landed(wall20()); report(A); s = page(20); tag(s); wall(s.c, A); toast(s, 'Australia is stuck in', action='Peel off'); end7(s, '03-stuck.png')
