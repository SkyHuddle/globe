"""03 Looking, and 07 Back on the Map. Both stand on the globe itself, from the same function as map-tab/01-home (q_globe.picture), so its light ends before the screen does.
flock /tmp/globe.lock python3 screens/q_photos_3.py"""
import q_globe as QG
import u_kit as K
from q_photos_art import *
WORLD = cities()
IN = lambda iso, *names: [c for c in WORLD if c['country'] == iso and (not names or c['name'] in names)]


def lay_ball(s, cx, cy, r):
    """The globe, r points in radius round (cx, cy), as the ground of the whole screen: call it first. Returns lat, lon -> x, y (points), or None behind the edge."""
    g, px = QG.picture(dict(QG.CAMERA, cx=round(cx * 3), cy=round(cy * 3), radius=round(r * 3))); s.blit(px, 0, 0); space(s); s.globe = g
    def at(la, lo): x, y, v, z = g.project(la, lo); return (float(x) / 3, float(y) / 3) if v and z > .05 else None
    return at


def glow(s, x, y, col, r):
    c = s.c; c.drawCircle(x, y, r, paint(shader=skia.GradientShader.MakeRadial(skia.Point(x, y), r, [T.rgba(col, .75), T.rgba(col, .22), T.rgba(col, 0)], [0, .45, 1])))
    s.changed()


def looking():
    s = Screen(); at = lay_ball(s, 201, 430, 185)
    L = [((-11.8, -74.4), 3, 'SA'), ((-20.6, -45), 3, 'SA'), ((21, -102), 3, 'NA'), ((65.2, -18.5), 3, 'EU'), ((54.4, -2.2), 4, 'EU'), ((28.2, -11), 3, 'AF'), ((39.6, -8.2), 2, 'EU')]; assert sum(n for _, n, _ in L) == 21
    P = [(*at(*p), n, c) for p, n, c in L]
    for x, y, n, c in P: glow(s, x, y, WHITE, 15); s.c.drawOval(skia.Rect.MakeXYWH(x - 10, y - 4.4, 20, 8.8), paint(WHITE, .7, stroke=1.4)); s.changed()
    px, py = P[-1][:2]; ax, ay = 214, 470; q = 66; path_dots(s, (ax + q / 2 - 2, ay - q / 2 - 8), (px - 13, py - 10), (-6, -8), 6)
    s.c.save(); s.c.translate(ax, ay); s.c.rotate(-6); s.c.drawPath(rrect(-q / 2, -q / 2, q, q, 14), paint(T.BLACK, .55, blur=8)); photo(s, 'tram', -q / 2, -q / 2, q, r=14, line=.55); s.c.restore(); s.changed()
    for x, y, n, c in sorted(P, key=lambda t: t[1]): QG.drop(s, x, y, n)
    put(s, 'Found 21 places', MARGIN, 97, 'title'); put(s, 'So far, from your newest photos', MARGIN, 120, 'caption', TEXT_2)
    y = 688; s.c.drawPath(capsule(MARGIN, y, CONTENT_W, 5), paint(WHITE, .18)); s.c.drawPath(capsule(MARGIN, y, CONTENT_W * .55, 5), paint(WHITE)); s.changed()
    put(s, 'Nothing is added yet. We’ll tell you when it’s done.', MARGIN, y + 32, 'caption', TEXT_2)
    w = wide('Stop', 'body', True) + 44; quiet_button(s, 'Stop', MARGIN, FOOT, w); quiet_button(s, 'Keep using the app', MARGIN + w + 8, FOOT, CONTENT_W - w - 8); finish(s, '03-looking.png')


HAD = IN('USA')[:3] + IN('ITA', 'Rome') + IN('MEX', 'Mexico City', 'Oaxaca')
NEW = [c for k, L in FOUND.items() for c in WORLD if c['country'] == MT._ISO[k] and c['name'] in [r[0] for r in L]]
for k, n in OTHERS.items():
    C = [c for c in IN(MT._ISO[k]) if c not in HAD]
    if k == 'united_states': C = [c for c in C if c['name'] in ('San Francisco', 'New York', 'New Orleans', 'Moab', 'Seattle', 'Denver')]
    NEW += C[:n]
assert len(HAD) == 6 and len(NEW) == N and len(HAD + NEW) == AFTER[2], (len(HAD), len(NEW))


def message(s, title, action, photos, q=42):
    """The app's own message, its words moved right to let three of the found photos stand in it, fanned, their heads out over its edge."""
    keep = K.INSET; K.INSET = INSET + 88
    try: x, y, w, h = toast(s, title, action=action)
    finally: K.INSET = keep
    c = s.c
    for n, dx, dy, t in zip(photos, (-19, 19, 0), (3.5, 3.5, -2), (-13, 13, 0)):
        c.save(); c.translate(INSET + 36 + dx, y + 17 + dy); c.rotate(t); p = rrect(-q / 2, -q / 2, q, q, 10); c.save(); c.translate(0, 2.5); c.drawPath(p, paint(T.BLACK, .5, blur=5)); c.restore()
        photo(s, n, -q / 2, -q / 2, q, r=10, line=0); c.drawPath(p, paint(WHITE, stroke=2)); c.restore(); s.changed()


def added():
    """The payoff: the cities count lights up in the continents' coral, as 165 does on large-text/01, and the message shows what was found."""
    s = Screen(); lay_ball(s, 201, 456, 190); QG.cities = lambda *a, **k: HAD + NEW
    for x, y, n in QG.groups(s.globe, spread=66): QG.marker(s, x, y) if n == 1 else QG.drop(s, x, y, n); print('   ', round(x), round(y), n)
    counts_row(s, AFTER, colors=(WHITE, WHITE, COL['NA'])); wheel_button(s); message(s, f'{N} places added', 'Undo', ('lake', 'lighthouse', 'minaret')); chrome(s, 0); finish(s, '07-added.png')


if __name__ == '__main__': looking(); added()
