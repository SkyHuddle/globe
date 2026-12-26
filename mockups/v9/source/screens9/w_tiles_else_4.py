"""Tiles elsewhere 4: w_map_tab_3.py with a square of map in front of each result.  python3 w_tiles_else_4.py [swatch|both]
Map tab 3: the plus. "Add a place" rises to just under the counts; one left edge, a plus only where something new would be added."""
from w_map_tab_common import *
from screens.r2_04_zoom_country import rings
from b_country_stack_4 import keyboard
import m_tiles as MT
KIND = (sys.argv + ['swatch'])[1]
# Ireland is not one of the module's twenty: named here, for this one swatch, without touching the module
MT._ISO['ireland'] = 'IRL'; MT._WID.setdefault('IRL', '372'); MT.CONTINENT_COLOUR['ireland'] = YELLOW; MT.FRAMING['ireland'] = dict(lat=53.4, lon=-8.1, k=16, cx=300, line=1.8)
TOP, X, NX, R = 134, MARGIN, 76, 386


def silhouette(s, iso, cx, cy, size, col):
    """A country you have no sticker for yet: its plain shape."""
    P = [p[0] for p in rings(iso)]; k = np.cos(np.radians(np.concatenate(P)[:, 1].mean())); q = [np.c_[p[:, 0] * k, -p[:, 1]] for p in P if len(p) > 8]; a = np.concatenate(q); lo, hi = a.min(0), a.max(0); f = size / (hi - lo).max(); m = (lo + hi) / 2
    path = skia.Path()
    for p in q: path.addPoly([skia.Point(float(cx + (u - m[0]) * f), float(cy + (v - m[1]) * f)) for u, v in p], True)
    s.c.drawPath(path, paint(WHITE, stroke=4.5)); s.c.drawPath(path, paint(col)); s.changed()


def plus(s, cx, cy):
    s.c.drawCircle(cx, cy, 17, paint(WHITE, .16)); p = paint(WHITE, stroke=2.4); s.c.drawLine(cx - 6.5, cy, cx + 6.5, cy, p); s.c.drawLine(cx, cy - 6.5, cx, cy + 6.5, p); s.changed()


def chevron(s, cy): icon(s, 'caret-right', R - 8, cy, 16, TEXT_2, weight='bold'); s.changed()


b_common.NAMES = spaced(); s = globe_screen(); c = s.c
c.drawRect(skia.Rect.MakeWH(402, 874), paint(GROUND, .58)); s.changed()
glass(s, 0, TOP, 402, 800, RADIUS.sheet); c.drawPath(capsule(201 - 18, TOP + 7, 36, 5), paint(WHITE, .38)); s.changed()
put(s, 'Add a place', X, TOP + 50, 'headline')
w = wide('Cancel', 'body', True) + 32; c.drawPath(capsule(R - w, TOP + 19, w, 44), paint(WHITE, .14)); s.changed(); put(s, 'Cancel', R - w / 2, TOP + 47, 'body', align='center', strong=True)
y = TOP + 79; c.drawPath(capsule(X, y, 370, 44), paint(WHITE, .12)); c.drawPath(capsule(X + .75, y + .75, 368.5, 42.5), paint(WHITE, .85, stroke=1.5)); s.changed()
icon(s, 'magnifying-glass', 38, y + 22, 19, WHITE, weight='bold'); w = text(s, 'Lis', 56, y + 28.2, optical=False, **dict(TYPE['body'])); c.drawPath(capsule(56 + w + 2, y + 11, 2.2, 22), paint(YELLOW)); icon(s, 'x-circle', R - 22, y + 22, 21, TEXT_2, weight='fill'); s.changed()
y += 54
visits = next(x for x in cities() if x['name'] == 'Lisbon')['years']; assert len(visits) == 3
H = 71; rest = dict(size=20, width='semiexpanded', weight='medium', tracking_em=-.008)
for i, (tail, where, key, new) in enumerate([('bon', 'Portugal', 'portugal', False), ('le', 'Illinois, United States', 'united_states', True), ('more', 'Ireland · New country', None, True)]):
    m = y + H / 2
    if i: hairline(s, NX, R, y)
    MT.tile(s, key or 'ireland', X, m - 24, 48, 48)
    if KIND == 'both' and key: MT.sticker(s, key, X + 40, m + 15, 27)
    a = text(s, 'Lis', NX, m - 1.5, optical=False, **dict(TYPE['row'])); text(s, tail, NX + a, m - 1.5, color=T.rgba(WHITE, .88), optical=False, **rest); s.changed()
    put(s, where, NX, m + 19, 'caption', TEXT_2)
    if new: plus(s, R - 17, m)
    else: put(s, 'Visited 3 times', R - 24, m + 5.4, 'caption', WHITE, 'right'); chevron(s, m)
    y += H
hairline(s, NX, R, y); m = y + H / 2
c.drawPath(rrect(X, m - 24, 48, 48, RADIUS.tile), paint(WHITE, .14)); s.changed(); icon(s, 'map-pin', X + 24, m, 25, WHITE, weight='fill')
text(s, 'Drop a pin on the map', NX, m - 1.5, **rest); s.changed(); put(s, 'Move the globe under the pin', NX, m + 19, 'caption', TEXT_2); chevron(s, m); print('rows end', y + H, 'keyboard 576')
keyboard(s); save(s, OUT + '03-add-tiles.png' if KIND == 'swatch' else '/home/user/v2/out/v7/tiles-elsewhere/03-both.png')
