"""6: page 2 with Australia waiting. The count already says 20; the place it will take is drawn, empty."""
from w_passport_common import *
s = page7(2); W = the_wall(s, 20); k, cx, cy, w, t = slot(W); c = s.c
c.save(); c.translate(cx, cy); c.rotate(t); p = outline(k, w + 2); c.drawPath(p, paint(PINK, .22)); q = paint(COVER, stroke=1.6); q.setPathEffect(skia.DashPathEffect.Make([5, 4], 0)); c.drawPath(p, q); c.restore(); s.changed()
say(s, 'Australia', cx - 1, cy + 18, 'caption', INK, 'center', strong=True)
end7(s, '06-a-country-is-waiting.png', dot=2, dot_color=COL['OC'])
