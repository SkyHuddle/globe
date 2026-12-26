"""4: Japan's sticker turned over, where it was stuck. The back of the vinyl, grown just enough to read; everything round it steps back,
because a tap anywhere out there turns it back. Only what the app was told: dates if there are any, cities, never a trip's length."""
from y_passport_common import *
from scenes import world_data as WD                          # the same data as Places: four cities, one year, no month known
C_ = [q for q in WD.cities() if q['country'] == 'JPN']; years = sorted({v for q in C_ for v in q['years']}); cities = [q['name'] for q in C_]; assert len(cities) == 4 and years == [2024]
s = page7(2); W_ = the_wall(s, 19); c = s.c; k, cx, cy, sw, t = slot(W_, 'japan')
chrome(s, 2); s.changed(); c.drawRect(skia.Rect.MakeWH(402, 874), paint(GROUND, .5)); s.changed(); WORDS.clear(); COVERS.clear(); INKED.clear()      # all of it, bar and page links too
w, h, pad = 216, 226, 16; x0, y0 = round(cx - w / 2), round(cy - h / 2); x1 = x0 + w; a, b = x0 + pad, x1 - pad
edge = rrect(x0 - 5, y0 - 5, w + 10, h + 10, RADIUS.card + 5); card = rrect(x0, y0, w, h, RADIUS.card)
shadow(s, edge, dy=16, blur=20, alpha=.5); shadow(s, edge, dy=3, blur=4, alpha=.3); c.drawPath(edge, paint(WHITE)); c.drawPath(card, paint(COL['AS']))      # white die-cut edge, the continent's colour inside
c.save(); c.clipPath(card, True);
for u, v, al in ((112, 150, .12), (159, 171, .09)): p = skia.Path(); p.addPoly([skia.Point(x0 + u + 66, y0 - 6), skia.Point(x0 + v + 66, y0 - 6), skia.Point(x0 + v - 66, y0 + h + 6), skia.Point(x0 + u - 66, y0 + h + 6)], True); c.drawPath(p, paint(WHITE, al))
c.restore(); s.changed()
say(s, 'Japan', a, y0 + 36, 'headline', INK); say(s, f'Visited {years[0]}', a, y0 + 59, 'caption', INK); hairline(s, a, b, y0 + 72, 'paper')
y = y0 + 95; x2 = a + 98
for i, n in enumerate(cities[:4]): say(s, n, (a, x2)[i % 2], y + 23 * (i // 2), 'body', INK)
if len(cities) > 4: say(s, f'{len(cities) - 4} more', a, y + 46, 'body', INK_2)
primary_button(s, 'Open in Places', a, y0 + h - 90, w - 2 * pad, on='colour'); m = y0 + h - 21; tw_ = wide('Tap to turn back', 'caption'); x = (x0 + x1 - tw_ - 22) / 2
icon(s, 'arrow-u-up-left', x + 7, m, 15, INK, weight='bold'); s.changed(); say(s, 'Tap to turn back', x + 22, m + 5.4, 'caption', INK)
print('card', x0, y0, x1, y0 + h, 'columns end', x2 + max(wide(n, 'body') for n in cities[1::2]), b); status_bar(s); home_indicator(s); print(s.save(OUT7 + '04-turned-over.png'))
