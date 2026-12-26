"""3: the instant it lands, a little crooked. The page is the page of 1 and 4: no other sticker moves. Its own outline runs outward once, under its neighbours' rims. The dot is gone."""
from q_stick_it_in_common import *
def tag(s, cx=251.2, cy=140, lines=('First time in Oceania',), tilt=-2.5, st='label'):
    """A small vinyl label of the same make as the stickers: white cut edge, thin shadow, one band of light. It stands between the title and the count it belongs to."""
    c = s.c; w = max(wide(q, st, True) for q in lines) + 12.5; hh = 7 + 16.5 * len(lines); r_ = min(13, hh / 2 + 3); box = rrect(-w / 2 - 2.6, -hh / 2 - 2.6, w + 5.2, hh + 5.2, r_)
    for dy, b, al in ((1.4, 1.5, .42), (2.6, 4, .20)): c.save(); c.translate(cx, cy + dy); c.rotate(tilt); c.drawPath(box, skia.Paint(AntiAlias=True, Color=T.rgba(T.BLACK, al), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, b))); c.restore()
    c.save(); c.translate(cx, cy); c.rotate(tilt); c.drawPath(box, paint(WHITE)); c.drawPath(rrect(-w / 2, -hh / 2, w, hh, r_ - 2.6), paint(PINK)); c.save(); c.clipPath(box, True)
    for a, b, al in ((-w * .34, -w * .20, .20), (-w * .14, -w * .10, .15)): p = skia.Path(); p.addPoly([skia.Point(a + 12, -26), skia.Point(b + 12, -26), skia.Point(b - 14, 26), skia.Point(a - 14, 26)], True); c.drawPath(p, paint(WHITE, al))
    c.restore(); s.changed()
    for i, q in enumerate(lines): say(s, q, 0, (-2.8 if len(lines) > 1 else 4.4) + 16.5 * i, st, INK, 'center', strong=True)
    c.restore(); s.changed()
def landed(A, by=-4): return [[k, x, y, w, t + by] if k == 'australia' else [k, x, y, w, t] for k, x, y, w, t in A]      # at rest again: only the hand's small tilt stays
if __name__ == '__main__':
    A = landed(wall20()); report(A); s = page(20); tag(s); press_mark(s, *slot(A)); wall(s.c, A); s.changed(); toast(s, 'Australia is stuck in', action='Peel off'); end8(s, '03-stuck.png')
