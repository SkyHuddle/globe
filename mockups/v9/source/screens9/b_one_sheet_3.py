"""One sheet 3: Mexico tapped on the globe. It lifts there and opens here, in the same moment."""
from b_one_sheet_common import *
R = 2250
CAM = dict(cx=603, cy=138 * 3 + R, radius=R, lat0=-26, lon0=-97, roll_deg=-4)
s = globe_screen(CAM, highlight='MEX'); wheel_button(s); print('Mexico City', at(s, 19.43, -99.13))
sheet(s, 'half', subtitle='Showing Mexico'); c = s.c; y = 550; top = 88; row = 44
bar(s, y, top, 'MEX', 'mexico', 'Mexico', 'March 2026', body=top + 3 * row + 8)
NAMES6 = [('Mexico City', '2026'), ('Puebla', '2026'), ('Oaxaca', '2026'), ('Querétaro', '2026'), ('Guadalajara', '2023')]
have = {x['name']: str(max(x['years'])) for x in cities() if x['country'] == 'MEX'}
for n, yr in NAMES6: assert have[n] == yr, (n, have[n])
y += top
for i in range(3):
    c.drawRect(skia.Rect.MakeXYWH(32, y + i * row, 338, 2 / 3), paint(INK, .28))
for i, (n, yr) in enumerate(NAMES6 + [('5 more', None)]):
    x = 32 if i % 2 == 0 else 212; b = y + (i // 2) * row + 28
    text(s, n, x, b, size=17, weight='semibold', color=INK, **SOFT)
    if yr: text(s, yr, 186 if i % 2 == 0 else 370, b, size=15, weight='medium', color=INK, align='right', **SOFT)
    else: icon(s, 'caret-down', 365, b - 5.5, 14, INK, weight='bold')
s.changed(); y += 3 * row + 8 + 10
c.drawPath(rrect(16, y, 370, 48, 24), paint(T.WHITE, .15)); s.changed()
text(s, 'Show all places', 201, y + 30, size=17, weight='semibold', align='center', **SOFT); print('ends', y + 48)
save(s, OUT + '03-country-from-globe.png')
