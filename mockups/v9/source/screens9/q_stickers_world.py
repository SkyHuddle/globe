"""The Overview's world as vinyl: every visited country is a small die-cut piece in its continent's colour (the US states page's recipe, one size down), all other land the paper's tan.

    import q_stickers_world as SW
    y = SW.world_vinyl(s, PX0 - 16.5, PX0 + PW - 11.5, y + 17, set(VISITS))      # the same call, size, place and return value as q_passport_common.world()

NOBODY'S VISIT IS CLAIMED AND NO COUNTRY IS LOST. Coasts keep their true shape. A piece's colour never lies on a neighbour's land, and its white rim is cut narrower
wherever it would hide much of a small neighbour (Ireland, Denmark, Panama, Slovenia, Albania ...: see spare()). The narrowest unvisited countries (KEEP) are drawn a hair fuller
and lie over the pieces' shadows, so they stay to be seen as tan land. At this size Western Europe is one sheet of vinyl (nine white
rims side by side would fill the countries); each country on it is cut from the next by a white line, and the countries in between that have not been visited
(Belgium and Luxembourg, Switzerland and Liechtenstein, Austria) are windows cut out of the sheet: the paper's tan shows through. check(visited) proves it, country by country.
Places too small to see (Iceland, Costa Rica) are drawn larger round their own middle, the Bahamas as a round bead."""
import sys, json; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9']
import numpy as np, skia
from functools import lru_cache
from scipy import ndimage as nd
import q_passport_common as Q8
from q_passport_common import paint, CREAM, WHITE, COL, CONT, PX0, PW, flat
import style_b as V                                           # contours -> path, the stickers' own
Q = 12                                                        # px a point, for cleaning shapes
LAND, SEAM, VINK, THICK = 0xFFCFC4AA, CREAM, 0xFF1C1B3A, 0xFFBCB6AF
OUTW, INKW, CUT = 1.15, .62, .62                              # white rim, ink line, the white cut between two countries on one sheet
SHEET = ('PRT', 'ESP', 'FRA', 'NLD', 'DEU', 'ITA')            # one sheet of vinyl where they touch
WINDOWS = dict(BEL=('056', '442'), CHE=('756', '438'), AUT=('040',))      # world-atlas ids: not visited, but inside or against the sheet
LARGER = dict(ISL=1.32, CRI=1.35, JPN=1.12); CLOSE = dict(GRC=.75, CAN=.95, JPN=.5, GBR=.3)
LEAST = dict(GRC=.6, ITA=.9, ESP=.5, GBR=2., CAN=2.5, JPN=.5)       # islands smaller than this many square points are left out
KEEP = {'372': .16, '208': .26, '591': .34, '192': .34, '558': .10, '222': .16, '388': .2, '332': .16, '214': .12, '807': .16, '008': .16, '705': .20, '203': .06, '084': .16, '499': .1, '070': .06}      # Ireland, Denmark, Panama, Cuba, Nicaragua, El Salvador, Jamaica, Haiti, Dominican Republic, North Macedonia, Albania, Slovenia, Czechia, Belize, Montenegro, Bosnia: how much fuller each is drawn, in points
dt = nd.distance_transform_edt
@lru_cache(None)
def _neighbours():
    """Every country's number in the world file, and its short name where the app has one."""
    d = json.load(open('/home/user/v2/node_modules/world-atlas/countries-50m.json')); back = {v: k for k, v in Q8.ISO.items()}
    return [(g['id'], back.get(g['id']), g['properties']['name']) for g in d['objects']['countries']['geometries'] if g.get('id') not in (None, '010')]

@lru_cache(None)
def _raw(i):
    """One country's rings by its number in the world file."""
    d = json.load(open('/home/user/v2/node_modules/world-atlas/countries-50m.json')); (sx, sy), (tx, ty) = d['transform']['scale'], d['transform']['translate']
    arcs = [np.cumsum(np.array(a, float), 0) * (sx, sy) + (tx, ty) for a in d['arcs']]; g = next(g for g in d['objects']['countries']['geometries'] if g.get('id') == i)
    def ring_(ring): r = np.concatenate([arcs[k] if k >= 0 else arcs[~k][::-1] for k in ring]); return np.stack([r[:, 0] - 360 * np.cumsum(np.r_[0, np.round(np.diff(r[:, 0]) / 360)]), r[:, 1]], 1)      # unwrapped at the date line, or Russia lies across Canada
    return [[ring_(ring) for ring in poly] for poly in (g['arcs'] if g['type'] == 'MultiPolygon' else [g['arcs']])]

class Map:
    """Shapes in page points for one placing of the map."""
    def __init__(m, x0, x1, y0, top, foot):
        W0 = 2 * flat(np.array([180.]), np.array([0.]))[0][0]; m.k = (x1 - x0) / W0; m.yt = flat(np.array([0.]), np.array([top]))[1][0]; m.yf = flat(np.array([0.]), np.array([foot]))[1][0]; m.cx = (x0 + x1) / 2; m.y0 = y0
        m.ox, m.oy, m.W, m.H = int(PX0) - 4, int(y0 - 10), int((PW + 8) * Q), int(210 * Q)
    def at(m, lon, lat): x, y = flat(np.array([float(lon)]), np.array([float(lat)])); return m.cx + x[0] * m.k, m.y0 + (m.yt - y[0]) * m.k
    def path(m, R_):
        p = skia.Path(); p.setFillType(skia.PathFillType.kEvenOdd)
        for r in R_: x, y = flat(r[:, 0], r[:, 1]); p.addPoly([skia.Point(float(m.cx + a * m.k), float(m.y0 + (m.yt - b) * m.k)) for a, b in zip(x, y)], True)
        return p
    def raster(m, ps, z=1., stroke=0.):
        a = np.zeros((m.H, m.W), np.uint8); c = skia.Surface.MakeRasterDirect(skia.ImageInfo.MakeA8(m.W, m.H), a, m.W).getCanvas(); c.scale(Q, Q); c.translate(-m.ox, -m.oy)
        if z != 1.: b = max((p.getBounds() for p in ps), key=lambda b: b.width() * b.height()); c.translate(b.centerX(), b.centerY()); c.scale(z, z); c.translate(-b.centerX(), -b.centerY())
        for p in ps:
            c.drawPath(p, skia.Paint(AntiAlias=False))
            if stroke: c.drawPath(p, skia.Paint(AntiAlias=False, Style=skia.Paint.kStroke_Style, StrokeWidth=stroke))
        return a > 0

def _win(m, pad):
    ys, xs = np.nonzero(m); P = int(pad * Q); return slice(max(ys.min() - P, 0), ys.max() + P), slice(max(xs.min() - P, 0), xs.max() + P)
def grow(a, r): w = _win(a, r + 1); o = np.zeros_like(a); o[w] = dt(~a[w]) <= r * Q; return o
def shrink(a, r): w = _win(a, 1); o = np.zeros_like(a); o[w] = dt(a[w]) > r * Q; return o
def shut(a, r): w = _win(a, 2 * r + 1); o = np.zeros_like(a); o[w] = dt(dt(~a[w]) <= r * Q) > r * Q; return o
def open_(a, r):
    w = _win(a, 1); o = np.zeros_like(a); s = dt(a[w]) > r * Q
    if s.any(): o[w] = dt(~s) <= r * Q
    return o
def least(a, area):
    l, n = nd.label(a); s = nd.sum(a, l, range(1, n + 1)) / Q ** 2; return np.isin(l, 1 + np.flatnonzero(np.asarray(s) >= area)) if n else a
def outline(a, m, sig):
    w = _win(a, 2); b = a[w]; f = nd.gaussian_filter(np.where(b, dt(b) - .5, .5 - dt(~b)).astype(np.float32), sig * Q); return V.outline(f, Q, m.ox + w[1].start / Q, m.oy + w[0].start / Q)

def _lay(c, edge, ink):
    """Shadow, the side of the sheet, white vinyl, the printed ink."""
    for dy, bl, al in ((1.7, 1.7, .26), (.9, .6, .46)): c.save(); c.translate(.25, dy); c.drawPath(edge, paint(0xFF33211A, al, blur=bl)); c.restore()
    c.save(); c.translate(.12, .5); c.drawPath(edge, paint(THICK)); c.restore(); c.drawPath(edge, paint(0xFF5E4F2C, .34, stroke=.45)); c.drawPath(edge, paint(WHITE)); c.drawPath(ink, paint(VINK))
def _light(c, edge, sheen=1.):
    b = edge.getBounds(); w, h = b.width(), b.height(); t = min(w, h); c.save(); c.clipPath(edge, True); x = b.left() + .26 * w
    for u, v, al in ((0, .26, .25), (.36, .44, .18)): p = skia.Path(); p.addPoly([skia.Point(x + q * t + e * .55 * h / 2, b.centerY() - e * h / 2) for q, e in ((u, 1), (v, 1), (v, -1), (u, -1))], True); c.drawPath(p, paint(WHITE, al * sheen))
    c.restore()

def pieces(m, visited):
    """[(countries, {iso: its own land}, all of it, the knife line, windows)], the sheet of Western Europe first."""
    by = {}
    for iso, R_ in Q8.world_rings():
        if iso in visited: by.setdefault(iso, []).append(m.path(R_))
    skip = {q for v in WINDOWS.values() for q in v}; lands = {i: a for i, iso, _ in _neighbours() if iso not in visited and i not in skip for a in [m.raster([m.path(R_) for R_ in _raw(i)])] if a.sum() > .4 * Q ** 2}
    for i in lands: lands[i] = grow(lands[i], KEEP[i]) if i in KEEP else lands[i]
    others = np.any(list(lands.values()), 0) & ~np.any([m.raster(v) for v in by.values()], 0)
    out = []; sheet = [i for i in SHEET if i in by]
    for g in ([sheet] if sheet else []) + [[i] for i in by if i not in sheet and i != 'BHS']:
        own = {}
        for i in g:
            a = m.raster(by[i], LARGER.get(i, 1.)); size = a.sum() / Q ** 2; big = size > 250
            a = least(a, LEAST.get(i, .5)); a = shut(a, CLOSE.get(i, .55 if big else .28)); b = open_(a, .40 if big else .16) | (a if size < 12 else np.zeros_like(a)); a = least(b, LEAST.get(i, .5))
            l, n = nd.label(~a); s = nd.sum(~a, l, range(1, n + 1)) / Q ** 2; a = a | np.isin(l, 1 + np.flatnonzero(np.asarray(s) < 3))      # ponds
            if i in SHEET + ('GRC', 'JPN'): thin = a & ~open_(a, .85); a = a | (grow(thin, .34) if thin.any() else thin)      # Portugal, Italy's boot, Crete, Hokkaido: width for colour between two ink lines
            if size < 60 and len(g) == 1: a = grow(a, .24 if i == 'GBR' else .10 if i == 'MAR' else .30)
            if i == 'ISL': a = open_(shut(a, .3), .55)
            if i == 'GBR': a = np.roll(open_(shut(a, .32), .5), (-int(.75 * Q), -int(.45 * Q)), (0, 1))      # a hair to the north-west, so the Channel stays open       # an island's own width for colour between two ink lines
            if i == 'GBR': a = a | grow(m.raster([m.path(R_) for R_ in _raw('826') if -8.3 < R_[0][:, 0].mean() < -5.6 and 54 < R_[0][:, 1].mean() < 55.3]), .12)      # Northern Ireland, a piece of its own beside Ireland
            own[i] = a if i in ('JPN', 'CAN', 'USA', 'ISL') else a & ~others      # those four have no neighbour's land to respect here
        win = {n: m.raster([m.path(R_) for q in ids for R_ in _raw(q)]) for n, ids in WINDOWS.items()} if len(g) > 1 else {}; u = np.any(list(own.values()), 0); hole = np.any(list(win.values()), 0) if win else np.zeros_like(u)
        if len(g) > 1:                                         # a gap no wider than a coastline's wobble goes to the nearer neighbour, never a window's land
            D_ = np.stack([dt(~own[i]) for i in g]); who = D_.argmin(0); fill = grow(shut(u | hole, .5), .30) & ~hole; fill &= ~(grow(hole, .30) & ~shut(u | hole, .5)); fill &= ~others; soft = [nd.gaussian_filter(fill * (who == j).astype(np.float32), .22 * Q) for j in range(len(g))]; who = np.argmax(soft, 0); own = {i: (fill & (who == j)) for j, i in enumerate(g)}; u = fill
        knife = shut(grow(u | hole, OUTW), 1.9); l, n = nd.label(~knife); s = nd.sum(~knife, l, range(1, n + 1)) / Q ** 2; knife = spare(knife | np.isin(l, 1 + np.flatnonzero(np.asarray(s) < 7)), u | hole, lands); out.append((g, own, u, knife, win))
    return out

def spare(knife, u, lands, most=.10):
    """The white is cut back where it would hide more than a tenth of a neighbour: as far as needed, never closer than a quarter of a point to the colour."""
    w = _win(knife, .5); d = dt(~u[w]) / Q; k = knife[w].copy()
    for a in lands.values():
        b = a[w]; n = a.sum()
        if not (b & k).any(): continue
        for o in (OUTW, .9, .7, .55, .4, .25):
            if (b & k & (d <= o)).sum() <= most * n: break
        k &= ~(b & (d > o))
    k = (open_(k, .16) | (d <= .25) & k); o = np.zeros_like(knife); o[w] = k; return o

@lru_cache(4)
def _made(x0, x1, y0, visited, top, foot): m = Map(x0, x1, y0, top, foot); return m, pieces(m, visited)

def seams(c, land, tan, coast):
    c.save(); c.clipPath(land, True); c.save(); c.clipPath(coast, skia.ClipOp.kDifference, True)
    for p in tan: c.drawPath(p, paint(SEAM, stroke=.45))
    c.restore(); c.restore()

def world_vinyl(s, x0, x1, y0, visited, top=83.7, foot=-55.5):
    m, P = _made(x0, x1, y0, frozenset(visited), top, foot); c = s.c; clip = skia.Rect.MakeLTRB(PX0 + 14, y0 - 6, PX0 + PW - 3, y0 + 192)
    tan = [m.path(R_) for iso, R_ in Q8.world_rings() if iso not in visited]; big_ = m.raster(tan, stroke=.12); small = np.any([grow(m.raster([m.path(R_) for R_ in _raw(i)]), v) for i, v in KEEP.items()], 0); small = least(small, .3); land = outline(least(open_(shut(big_, .30), .22), .5) | small, m, .22); coast = outline(small & ~grow(m.raster([m.path(R_) for i, iso, _ in _neighbours() if iso not in visited and i not in KEEP for R_ in _raw(i)]), .30), m, .12)      # a narrow country's own shore is not eaten by the seams
    c.save(); c.clipRect(clip); c.drawPath(land, paint(LAND)); seams(c, land, tan, coast)
    near = lambda g: len(g) > 1 or g[0] in ('GBR', 'GRC', 'MAR')      # across a narrow sea from each other: all their white first, then the print, so no rim lies on a neighbour's coast
    P = sorted(P, key=lambda q: (near(q[0]), q[2].sum() < 250 * Q ** 2, np.nonzero(q[2].any(1))[0].mean())); blank = skia.Path()
    for g, own, u, knife, win in P:
        if near(g): _lay(c, outline(knife, m, .45), blank)
    for g, own, u, knife, win in P:
        size = u.sum() / Q ** 2; big = size > 250 and len(g) == 1; ink = outline(u, m, .32 if big else .2); edge = outline(knife, m, .45)
        if near(g): c.drawPath(ink, paint(VINK))
        else: _lay(c, edge, ink)
        w = INKW if big else .46; inside = shrink(u, w); tiny = u & ~least(u, 3.); inside |= shrink(u, .22) & tiny      # Northern Ireland: colour first, a hair of ink
        if len(g) > 1: c.drawPath(outline(shrink(u, w + .2), m, .12), paint(WHITE))      # the white of the sheet, seen in the cuts between two countries; ink stays round the outside only
        for i in g:
            a = inside & shrink(own[i], CUT / 2) if len(g) > 1 else inside; c.drawPath(outline(a, m, .3 if big else .16), paint(COL[CONT[i]]))
        _light(c, edge, 1. if big else .8)
        for n, a in win.items(): window(c, m, a)
    over = small & ~np.any([k for *_, k, _ in P], 0); q = outline(over, m, .14); c.drawPath(q, paint(LAND, .80)); seams(c, q, tan, coast); c.restore()      # small neighbours lie over the pieces' shadows; s.changed()
    if 'BHS' in visited:
        a, b = m.at(-75.6, 25.3); o = lambda r: (lambda p: (p.addCircle(a, b, r), p)[1])(skia.Path()); _lay(c, o(3.5), o(2.55)); c.drawPath(o(2.0), paint(COL['NA'])); s.changed()
    return y0 + (m.yt - m.yf) * m.k

def window(c, m, a):
    """A country not visited, inside the sheet: a hole with the paper's land in it, and the sheet's own small shadow on its upper edge."""
    p = outline(a, m, .14); c.drawPath(p, paint(WHITE)); q = outline(shrink(a, .24), m, .12); c.drawPath(q, paint(LAND)); c.save(); c.clipPath(q, True); c.drawPath(q, paint(0xFF33211A, .30, stroke=.5)); c.restore()

def check(visited, x0=PX0 - 16.5, x1=PX0 + PW - 11.5, y0=240., top=83.7, foot=-55.5):
    """Country by country: is the middle of every visited country in a coloured piece, and of every other country not? -> (visited shown, wrongly coloured)"""
    m, P = _made(x0, x1, y0, frozenset(visited), top, foot); colour = np.any([a for g, own, u, k, w in P for a in own.values()], 0); shown = sorted({i for g, own, *_ in P for i in own if own[i].any()} | ({'BHS'} & set(visited))); wrong = []; hidden = []
    d = json.load(open('/home/user/v2/node_modules/world-atlas/countries-50m.json')); back = {v: k for k, v in Q8.ISO.items()}
    for g in d['objects']['countries']['geometries']:
        i = g.get('id')
        if back.get(i) in visited or i in (None, '010'): continue
        a = m.raster([m.path(R_) for R_ in _raw(i)])
        if a.any() and i not in {q for v in WINDOWS.values() for q in v}: hid = float((a & np.any([k for *_, k, _ in P], 0)).sum() / a.sum()); hidden += [(g['properties']['name'], round(hid, 2))] if hid > .08 else []
        if a.any() and (f := (colour & a).sum() / a.sum()) > .2: wrong.append((g['properties']['name'], round(float(f), 2), round(a.sum() / Q ** 2, 2)))
    print('land under a rim (share of the country):', sorted(hidden, key=lambda q: -q[1])); return shown, wrong

if __name__ == '__main__':
    import q_passport_2 as O
    from q_passport_common import VISITS, end8
    shown, wrong = check(set(VISITS)); print(len(shown), 'visited shown', shown, '\nmissing', set(VISITS) - set(shown), '\nunvisited land under colour (share of the country, its size in square points)', wrong)
    keep = O.world; O.world = world_vinyl; end8(O.overview(), 'overview.png', '/home/user/v2/out/v9/stickers/'); O.world = keep
