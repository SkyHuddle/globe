"""Map tab 2: Mexico tapped. It lifts on the globe and a short coral card floats above the bar."""
from t_map_tab_common import *
R = 2250
CAM = dict(cx=603, cy=138 * 3 + R, radius=R, lat0=-26, lon0=-97, roll_deg=-4)       # v5's camera, cached
import b_common; b_common.NAMES = {n for n in NAMES if n not in ('Cleveland', 'San José')}   # rule: a marker the screen edge would cut in half is not drawn
s = home(CAM, highlight='MEX'); near_chrome(s); c = s.c
X, W, BOT = 21, 360, FLOAT_BOTTOM; HEAD, ROW, FOOT = 92, 44, 65
H = HEAD + 2 * ROW + FOOT; y = BOT - H                              # the card lines up with the bar and the plus
c.drawPath(rrect(X, y + 7, W, H, 30), paint(T.BLACK, .42, blur=13)); c.drawPath(rrect(X, y + 1.5, W, H, 30), paint(T.BLACK, .30, blur=3))
c.drawPath(rrect(X, y, W, H, 30), paint(CORAL)); s.changed()
put_sticker(s, 'mexico', 69, y + 45, 72)
text(s, 'Mexico', 120, y + 43, size=26, width='semiexpanded', weight='bold', color=INK, tracking_em=-.012)
a = f'{count("MEX")} cities'; assert a == '10 cities'
text(s, a + '  ·  Last visit March 2026', 120, y + 67, size=15, weight='semibold', color=INK, **SOFT)
c.drawCircle(350, y + 36, 15, paint(INK, .13)); s.changed(); icon(s, 'x', 350, y + 36, 15, INK, weight='bold')
have = {x['name']: str(max(x['years'])) for x in cities() if x['country'] == 'MEX'}
y += HEAD
for i, (n, yr) in enumerate([('Mexico City', '2026'), ('Puebla', '2026'), ('Oaxaca', '2026'), ('Guadalajara', '2023')]):
    assert have[n] == yr, (n, have[n]); x = 38 if i % 2 == 0 else 212; b = y + (i // 2) * ROW + 28
    if i % 2 == 0: c.drawRect(skia.Rect.MakeXYWH(38, y + (i // 2) * ROW, 326, 2 / 3), paint(INK, .28)); s.changed()
    text(s, n, x, b, size=17, weight='semibold', color=INK, **SOFT); text(s, yr, x + 152, b, size=15, weight='medium', color=INK, align='right', **SOFT)
y += 2 * ROW + 4
c.drawPath(rrect(X + 9, y, W - 18, 52, 22), paint(INK)); s.changed()
w = measure('Open in Places', size=17, weight='semibold', **SOFT); x = 201 - (w + 22) / 2
text(s, 'Open in Places', x, y + 32, size=17, weight='semibold', **SOFT); icon(s, 'caret-right', x + w + 14, y + 26, 16, T.WHITE, weight='bold'); s.changed()
chrome(s, 0); save(s, OUT + '02-country.png')
