"""4: Japan's sticker turned over. The back of the vinyl comes up to reading size where the sticker was; the wall steps back."""
from w_passport_common import *
MON = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(); short = lambda d: f'{MON[int(d[5:7]) - 1]} {d[:4]}'
V7 = VISITS['JPN']; first = V7['first_date']; last = max([first] + [r['date'] for r in V7['returns']]); cities = [p[3] for p in V7['places']]; assert len(cities) == 6 and first == last      # one trip
s = page7(2); W_ = the_wall(s, 19); c = s.c; k, cx, cy, w, t = slot(W_, 'japan')
c.save(); c.clipPath(rrect(PX0, PY0, PW + 8, PH, (4, 14, 14, 4)), True); c.drawRect(skia.Rect.MakeXYWH(PX0, PY0, PW + 9, PH), paint(GROUND, .36)); c.restore(); s.changed()
w, h = 240, 358; x1 = R + 4; x0 = x1 - w; y0 = 283; pad = 18; a, b = x0 + pad, x1 - pad
card = rrect(x0, y0, w, h, RADIUS.card); edge = rrect(x0 - 5, y0 - 5, w + 10, h + 10, RADIUS.card + 5)
shadow(s, edge, dy=16, blur=20, alpha=.45); shadow(s, edge, dy=3, blur=4, alpha=.3); c.drawPath(edge, paint(WHITE)); c.drawPath(card, paint(COL['AS']))      # white die-cut edge, the continent's colour inside
c.save(); c.clipPath(edge, True)                                                # the vinyl's sheen, two bands on one slant
for u, v, al in ((150, 196, .13), (206, 220, .10)): p = skia.Path(); p.addPoly([skia.Point(x0 + u + 90, y0 - 6), skia.Point(x0 + v + 90, y0 - 6), skia.Point(x0 + v - 110, y0 + h + 6), skia.Point(x0 + u - 110, y0 + h + 6)], True); c.drawPath(p, paint(WHITE, al))
c.restore(); s.changed()
say(s, 'Japan', a, y0 + 40, 'headline', INK)
say(s, 'First and latest visit', a, y0 + 65, 'caption', INK); say(s, f'{short(first)} · {V7["days"]} days', a, y0 + 86, 'body', INK, strong=True)
y = y0 + 101; hairline(s, a, b, y, 'paper')
for i, n in enumerate(cities): say(s, n, a, y + 24 + 23.5 * i, 'body', INK); say(s, first[:4], b, y + 24 + 23.5 * i, 'caption', INK, 'right')
primary_button(s, 'Open in Places', a, y0 + h - 94, w - 2 * pad, on='colour'); m = y0 + h - 22; tw_ = wide('Tap to turn back', 'caption'); x = (x0 + x1 - tw_ - 22) / 2
icon(s, 'arrow-counter-clockwise', x + 7, m, 15, INK, weight='bold'); s.changed(); say(s, 'Tap to turn back', x + 22, m + 5.4, 'caption', INK)
print('last city', y + 24 + 23.5 * 5, 'button', y0 + h - 94); end7(s, '04-turned-over.png')
