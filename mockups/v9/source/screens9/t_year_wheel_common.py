"""Year wheel, TABS version (copied from b_year_wheel_common.py; the globes it reads are the v5 ones, already on disk).
Year wheel, shared: the traveller's years worked out from the data, the wheel, its hub, the names line, markers.

Years: passport/data.py dates win. A country's year is its first_date there. A city takes the year of the passport trip that
names it, if that is earlier than the one in scenes/world_data.py; every other city keeps world_data's year. World_data's 164
cities and 23 states are the only ones counted, so the totals stay 19 / 23 / 164."""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
import hashlib, os
import numpy as np, skia
from kit import *
from kit import nav
from kit.text import measure
from scenes.globe4b import Globe, STATES, _rings
from scenes.world_data import cities, COUNTRIES
from screens.r3_01_map import marker
from passport.data import VISITS, ORDER
from passport.util import CONT

OUT = '/mnt/project-files/mockups/v6/year-wheel/'; SCRATCH = '/home/user/v2/out/v5/year-wheel/'
INK = 0xFF14110A
COL = dict(NA=0xFFFF6A5A, SA=0xFF34D17F, EU=0xFFFFC53D, AF=0xFFFF9A3D, AS=0xFF9B8CFF, OC=0xFFFF7AB8)
NAME = {k: n for k, n, _ in COUNTRIES}
QUIET, FACE, RIM = 0xFF2C2E35, 0xFF17181C, 0xFF0C0D10

# ---- the years ---------------------------------------------------------------
YEAR = {k: int(VISITS[k]['first_date'][:4]) for k in ORDER}
_same = {'Sevilla': 'Seville', 'Fès': 'Fes'}
_trip = {}
for v in VISITS.values():
    for *_, n in v['places']: _trip[_same.get(n, n)] = v['first_date']
CITIES = cities()
for c in CITIES: c['first_year'] = min(c['first_year'], int(_trip.get(c['name'], '9999')[:4]))
YEARS = list(range(2014, 2027))
new_in = lambda y: [k for k in ORDER if YEAR[k] == y]
states_by = lambda y: [t for t in STATES if any(c['state'] == t and c['first_year'] <= y for c in CITIES)]
cities_by = lambda y: [c for c in CITIES if c['first_year'] <= y]
def totals(y): return [sum(v <= y for v in YEAR.values()), len(states_by(y)), len(cities_by(y))]
def back_in(y): return [k for k in ORDER if YEAR[k] < y and any(int(r['date'][:4]) == y for r in VISITS[k]['returns'])]
assert totals(2026) == [19, 23, 164] and all(c['first_year'] >= YEAR[c['country']] for c in CITIES)


# ---- globe -------------------------------------------------------------------
def planet(camera, visited, states):
    g = Globe(1206, 2622, **camera)
    f = SCRATCH + 'g-' + hashlib.md5(repr((sorted(camera.items()), sorted(visited), sorted(states))).encode()).hexdigest()[:10] + '.npy'
    if not os.path.exists(f): np.save(f, g.render(list(visited), list(states)))
    return g, np.load(f)


def sink(px, y0=520, y1=690, floor=.0):
    """The globe goes into the dark behind the wheel. y in pt."""
    y = (np.arange(px.shape[0]) + .5) / 3; t = np.clip((y - y0) / (y1 - y0), 0, 1); t = t * t * (3 - 2 * t)
    return (px * (1 - (1 - floor) * t)[:, None, None] + .5).astype(np.uint8)


def counts(s, vals, y=98, step=116):
    for i, (n, word) in enumerate(zip(vals, ('countries', 'states', 'cities'))):
        x = 201 + (i - 1) * step; word = {('cities', 1): 'city', ('countries', 1): 'country', ('states', 1): 'state'}.get((word, n), word)
        text(s, str(n), x, y, size=44, width='semiexpanded', weight='bold', tracking_em=-.025, align='center')
        text(s, word, x, y + 20, size=16, width='semiexpanded', weight='semibold', tracking_em=-.005, align='center')


def pins(s, g, cs, gap=24, h=14., big=None, bigh=26, top=150, bottom=560):
    """Markers for these cities; the busiest keep theirs, the rest give way. big: one name drawn larger and last."""
    P = []
    for c in sorted(cs, key=lambda c: (c['name'] != big, -c['nights'] * 2 - c['places'])):
        x, y, vis, z = g.project(c['lat'], c['lon']); x /= 3; y /= 3
        if not vis or z < .12 or not (10 < x < 392 and top < y < bottom): continue
        if all(abs(x - a) > gap * .62 or abs(y - b) > gap for a, b, _ in P): P.append((x, y, c['name']))
    for x, y, n in sorted(P, key=lambda p: (p[2] == big, p[1])): marker(s, x, y, bigh if n == big else h)
    s.changed(); return P


# ---- the wheel ---------------------------------------------------------------
CX, CY = 201, 858                      # the hub
R0, R1, GROW, STEP = 106, 192, 13, 24.  # inner and outer radius, how far the year at the pointer stands out, degrees a year
BEZ = 19                                # the dial round it, with the ticks


def wedge(a0, a1, r0, r1, cy, rad=5.):
    """A keystone with softened corners, a0..a1 in degrees clockwise from the top."""
    o = lambda r: skia.Rect.MakeLTRB(CX - r, cy - r, CX + r, cy + r); p = skia.Path()
    p.arcTo(o(r1), a0 - 90, a1 - a0, True); p.arcTo(o(r0), a1 - 90, a0 - a1, False); p.close()
    if rad:
        q = skia.Paint(AntiAlias=True, PathEffect=skia.CornerPathEffect.Make(rad)); d = skia.Path(); q.getFillPath(p, d); return d
    return p


def mix(c, k, to=0xFF0C0D10):
    f = lambda sh: int(((c >> sh) & 255) * (1 - k) + ((to >> sh) & 255) * k + .5) << sh
    return 0xFF000000 | f(16) | f(8) | f(0)


def lum(c):
    v = [((c >> k) & 255) / 255 for k in (16, 8, 0)]; v = [q / 12.92 if q <= .04045 else ((q + .055) / 1.055) ** 2.4 for q in v]
    return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]
def ratio(a, b): a, b = sorted((lum(a), lum(b))); return (b + .05) / (a + .05)


WIDE = 1.8                              # 'Sometime' is a word, not a year: its wedge is this many years wide


def wheel(s, at, slots, cy=CY, landed=None, pointer=True, shadow=True, words=74):
    """slots: [(label, [continent of each new country])] in order. words: labels further round than this many degrees are left off. at: the slot at the pointer (may be a fraction while turning).
    landed: how many of that year's countries have landed so far, a fraction for the one still filling; None = all."""
    c = s.c
    if shadow: c.drawCircle(CX, cy, R1 + BEZ + 4, paint(T.BLACK, .55, blur=16))
    c.drawCircle(CX, cy, R1 + BEZ, paint(RIM)); c.drawCircle(CX, cy, R1 + BEZ - .5, paint(T.WHITE, .20, stroke=1.))
    near = int(round(at)); low = 1e9; W = [WIDE if not l.isdigit() else 1. for l, _ in slots]; mid = [sum(W[:i]) + W[i] / 2 - .5 for i in range(len(W))]
    u = float(np.interp(at, range(len(mid)), mid)); last = mid[-1] + W[-1] / 2; first = mid[0] - W[0] / 2
    # ticks: all the way round, five to a year, so the dial goes on where the years stop
    for i in range(int((u - 5) * 5), int((u + 5) * 5) + 1):
        a = (i / 5 - u) * STEP
        if abs(a) > 100: continue
        main = i % 5 == 0; f = np.clip(1.12 - abs(a) / 95, .12, 1); inn = first <= i / 5 <= last
        c.save(); c.translate(CX, cy); c.rotate(a); L = 7.5 if main else 4.
        if abs(a) > 4: c.drawLine(0, -(R1 + BEZ - 4), 0, -(R1 + BEZ - 4 - L), paint(T.WHITE, float((.85 if main else .42) * f * (1 if inn else .55)), stroke=1.7 if main else 1.2))
        c.restore()
    for d in range(1, 6):                                                         # before the first year and after the last the wheel goes on, blank
        for q in (first - d + .5, last + d - .5):
            a = (q - u) * STEP
            if abs(a) < 100: c.drawPath(wedge(a - STEP / 2 + .62, a + STEP / 2 - .62, R0, R1, cy), paint(mix(FACE, .10 + .5 * min(1, abs(a) / 95))))
    for i, (label, ks) in sorted(enumerate(slots), key=lambda q: -abs(q[0] - at)):
        a = (mid[i] - u) * STEP; half = STEP * W[i] / 2
        if abs(a) > 100: continue
        w = max(0, 1 - abs(i - at)); r1 = R1 + GROW * w; gap = .62; a0, a1 = a - half + gap, a + half - gap
        fade = float(np.clip((abs(a) - 48) / 46, 0, 1)); dim = .13 * min(1, abs(a) / STEP) + .42 * fade ** 1.3
        p = wedge(a0, a1, R0, r1, cy); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
        c.drawPath(wedge(a0 - 1, a1 + 1, R0 - 2, r1 + 2, cy, 0), paint(mix(QUIET, dim * .8)))
        n = len(ks); col = None
        for j, k in enumerate(ks):
            q0, q1 = a0 + (a1 - a0) * j / n, a0 + (a1 - a0) * (j + 1) / n; full = 1. if landed is None or i != near else float(np.clip(landed - j, 0, 1))
            col = mix(COL[k], dim) if col is None else col; m = mix(COL[k], dim)
            tooth = r1 - 28; c.drawPath(wedge(q0 - .15, q1 + .15, R0 - 2, r1 + 2 if full == 1 else tooth, cy, 0), paint(m))     # the outer edge is one tooth for each new country
            if 0 < full < 1: c.drawPath(wedge(q0 - .15, q1 + .15, tooth - 1, tooth + 28 * full, cy, 0), paint(m))
            if full < 1:
                e = wedge(q0 + .5, q1 - .5, tooth + 28 * full, r1, cy, 0); c.drawPath(e, paint(mix(COL[k], .74)))
                if full > 0: c.drawPath(wedge(q0 - .15, q1 + .15, tooth + 28 * full - 1.2, tooth + 28 * full + 1.2, cy, 0), paint(T.WHITE))
        for j in range(1, n):                                                    # one slice for each new country: a notch from the outer edge
            q = a0 + (a1 - a0) * j / n; c.save(); c.translate(CX, cy); c.rotate(q); c.drawLine(0, -(r1 + 3), 0, -(r1 - 17 - 11 * w), paint(RIM, stroke=2.2)); c.restore()
        c.restore()
        if w > .5: c.drawPath(p, paint(T.WHITE, 1. if not ks else .0, stroke=2.))
        if abs(a) < words:                                                          # its name, on the flat of the wedge
            size = 21 + 5 * w; avail = 2 * (R0 + 34) * np.sin(np.radians(half)) - 6
            while measure(label, size=size, width='semiexpanded', weight='bold', tracking_em=-.03) > avail and size > 12.2: size -= .5
            ink = INK if ks else T.WHITE; base = col if ks else mix(QUIET, dim * .8); r = ratio(ink if ks else 0xFFFFFFFF, base); low = min(low, r)
            c.save(); c.translate(CX, cy); c.rotate(a); text(s, label, 0, -(R0 + 29 + 4 * w), size=size, width='semiexpanded', weight='bold', tracking_em=-.03, align='center', color=ink); c.restore()
    c.drawCircle(CX, cy, R0 - 3, paint(FACE)); c.drawCircle(CX, cy, R0 - 3.5, paint(T.WHITE, .10, stroke=1.))
    if pointer:
        y = cy - R1 - GROW - 4; tri = skia.Path().addPoly([skia.Point(CX - 10, y - 11), skia.Point(CX + 10, y - 11), skia.Point(CX, y + 1)], True)
        c.drawPath(tri, paint(T.BLACK, .5, blur=3)); q = paint(T.WHITE); q.setPathEffect(skia.CornerPathEffect.Make(2.5)); c.drawPath(tri, q)
    s.changed(); print('wheel: lowest label contrast %.1f' % low)


def slots(): return [(str(y), [CONT[k] for k in new_in(y)]) for y in YEARS]


# ---- hub and the line above ---------------------------------------------------
HUB = 806
def play(s, cy=HUB, on=False, d=68):
    c = s.c; c.drawCircle(CX, cy, d / 2, paint(T.WHITE))
    if on:
        for x in (-10.5, 3): c.drawRoundRect(skia.Rect.MakeXYWH(CX + x, cy - 12.5, 7.5, 25), 2, 2, paint(INK))
    else:
        t = skia.Path().addPoly([skia.Point(CX - 8.5, cy - 14), skia.Point(CX + 15.5, cy), skia.Point(CX - 8.5, cy + 14)], True); q = paint(INK); q.setPathEffect(skia.CornerPathEffect.Make(4)); c.drawPath(t, q)
    s.changed()


def ends(s, y=672): nav.nav_button(s, 'x', 37, y, 48); nav.nav_button(s, 'export', 365, y, 48)


def names(s, items, y=622, size=20):
    """items: (name, continent, state) with state 1 landed, .5 landing now, 0 still to come."""
    st = dict(size=size, width='semiexpanded', weight='bold', tracking_em=-.01); dot, g1, g2 = 11, 7, 18
    W = [measure(n, **st) for n, *_ in items]; tot = sum(W) + len(W) * (dot + g1) + (len(W) - 1) * g2; x = 201 - tot / 2
    if tot > 366: return names(s, items, y, size - .5)
    c = s.c
    for (n, k, on), w in zip(items, W):
        cx, cy = x + dot / 2, y - size * .36
        if on == 0: c.drawCircle(cx, cy, dot / 2 - 1, paint(COL[k], stroke=2.))
        elif on < 1:                                                             # landing now: a ring filling up
            c.drawCircle(cx, cy, dot / 2 - 1, paint(COL[k], stroke=2.)); c.save(); c.clipRect(skia.Rect.MakeLTRB(cx - 9, cy + dot / 2 - dot * on, cx + 9, cy + 9)); c.drawCircle(cx, cy, dot / 2, paint(COL[k])); c.restore()
        else: c.drawCircle(cx, cy, dot / 2, paint(COL[k]))
        text(s, n, x + dot + g1, y, color=T.WHITE if on else T.rgba(T.WHITE, .62), **st); x += dot + g1 + w + g2
    s.changed(); print('names', round(tot), size)


def save(s, name): nav.report(); status_bar(s); home_indicator(s); print(s.save(OUT + name))


# ---- the tab bar and the plus while they move -----------------------------------
def moving_chrome(s, dy, glass=1., icons=1., labels=1., selected=0):
    """t_common.chrome(s, 0), dy pt below its place. The glass, the icons and the words fade one after another."""
    from kit import nav3
    from kit.icons import icon
    def faded(k, draw):
        s.changed(); a = s.snapshot().astype(np.float32).copy(); draw(); s.changed()
        if k < 1: b = s.snapshot(); b[...] = (a + (b.astype(np.float32) - a) * k + .5).astype(np.uint8); s.changed()
    x, y, w, h = nav3.BAR3; y += dy; ax, ay, d = nav3.ADD; ay += dy; st = (w - 8) / 3
    def body(): nav.dark_glass(s, x, y, w, h); s.c.drawPath(capsule(x + 4 + st * selected, y + 4, st, h - 8), paint(T.WHITE, .19)); s.changed(); nav.dark_glass(s, ax, ay, d, d)
    def signs():
        for i, (_, n, z) in enumerate(nav3.TABS3): icon(s, n, x + 4 + st * (i + .5), y + 24.2, z, T.WHITE if i == selected else nav.SOFT, weight='fill')
        cx, cy, q = ax + d / 2, ay + d / 2, 10.6; p = paint(T.WHITE, stroke=3.3); s.c.drawLine(cx - q, cy, cx + q, cy, p); s.c.drawLine(cx, cy - q, cx, cy + q, p)
    def words():
        for i, (l, *_) in enumerate(nav3.TABS3): text(s, l, x + 4 + st * (i + .5), y + 49.4, size=10, weight='semibold', color=T.WHITE if i == selected else nav.SOFT, align='center', tracking_em=.006)
    if glass: faded(glass, body)
    if icons: faded(icons, signs)
    if labels: faded(labels, words)
