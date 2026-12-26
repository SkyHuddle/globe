"""Places tab, a country opened in place, in map tiles: what screens 02, 03, 08, 09, 10 share. On u_kit and m_tiles."""
from t_places_tab_common import state_shape, order as _order, KEY, BY, NAME, shape
from t_common import *
from screens.r2_04_zoom_country import pin_big
from passport.util import states, _area
from u_kit import *
from m_tiles import *
import m_tiles as MT
OUT = '/mnt/project-files/mockups/v7/places-tab/'
X, W = MARGIN, CONTENT_W
Y0, ROW, HEAD = 108, 44, 80                                  # first bar; one row (a full touch target); an opened card's dark head
SUN, CORAL = COL['EU'], COL['NA']
ORDER = [KEY[i] for i in _order()]
RED, RED_TEXT = 0xFFCF2A36, 0xFFFF9C96                       # the destructive tone: a fill for white words, and words on dark glass
QUIET = T.rgba(WHITE, .82)


def newscreen(): s = Screen(); ground(s); return s


def header(s, label='Latest first'):
    """The compact row of a scrolled list: title, search, order."""
    y = 58; put(s, 'Places', X, y + 31.5, 'headline'); w = wide(label, 'caption', True) + 50; x = RIGHT - w
    glass(s, x, y, w, 44); put(s, label, x + 18, y + 27.4, 'caption', strong=True); icon(s, 'caret-right', x + w - 21, y + 22.6, 13, WHITE, weight='bold', rotate=90); s.changed()
    round_button(s, 'magnifying-glass', x - 8 - 22, y + 22)


def head(s, country, y, facts):
    """An opened country's dark head: sticker, name, facts, and the round button that closes it."""
    sticker(s, country, X + 48, y + 42, 66); put(s, tile_name(country), X + 94, y + 39, 'headline'); put(s, facts, X + 94, y + 64, 'caption')
    cx, cy = RIGHT - 34, y + 33; s.c.drawCircle(cx, cy, 22, paint(WHITE, .17)); s.changed(); icon(s, 'caret-right', cx, cy - .8, 18, WHITE, weight='bold', rotate=-90); s.changed()


def pin(s, x, y, h=21, a=1.):
    z = h / (7.2 * 3.05 + 1.6); s.c.save(); s.c.translate(x, y); s.c.scale(z, z); pin_big(s, 0, 0, r=7.2); s.c.restore(); s.changed()


def leader(s, a, b):
    """From the true spot to a pin that had to stand aside."""
    s.c.drawLine(*a, *b, paint(INK, stroke=3.4)); s.c.drawLine(*a, *b, paint(WHITE, stroke=1.6)); s.c.drawCircle(*a, 3.6, paint(INK)); s.c.drawCircle(*a, 2.5, paint(WHITE)); s.changed()


def by_latest(C): return sorted(C, key=lambda k: (-max(k['years']), -k['nights'], k['name']))


def panel(s, x, y, w, h, r=20): glass(s, x, y, w, h, r)


def chevron(s, x, y, turn=0, size=12, col=T.rgba(WHITE, .62)): icon(s, 'caret-right', x, y, size, col, weight='bold', rotate=turn); s.changed()


def city_rows(s, C, x, y, w, add=None, pad=14):
    """Name, year, chevron: each row opens the place's sheet. The last row adds one."""
    for j, q in enumerate(C):
        yy = y + j * ROW
        if j: hairline(s, x + pad, x + w - pad, yy)
        put(s, q['name'], x + pad, yy + 28, 'body'); put(s, max(q['years']), x + w - pad - 13, yy + 27.4, 'caption', QUIET, 'right'); chevron(s, x + w - pad - 3, yy + 22)
    if add:
        yy = y + len(C) * ROW; hairline(s, x + pad, x + w - pad, yy); icon(s, 'plus', x + pad + 7, yy + 22, 15, WHITE, weight='bold'); put(s, add, x + pad + 23, yy + 28, 'body')


UK_FACTS = '{} cities · first 2016, latest 2026'
PX, PW = X + 10, 174                                         # the city panel in an opened country


def uk(s, y, C, facts):
    """The United Kingdom opened at y. Returns (bottom, panel top, project)."""
    H = HEAD + (len(C) + 1) * ROW + 10; box = (PW + 10 + 9, HEAD + 14, W - 9, H - 74)
    pr = tile_open(s, 'united_kingdom', X, y, W, H, pins=False, box=box); head(s, 'united_kingdom', y, facts)
    P = {q['name']: pr(q['lat'], q['lon']) for q in C}; at = dict(P)
    if 'Brighton' in P:
        u, v = P['Brighton']; at['Brighton'] = (u - 19, v + 25); leader(s, (u, v), (u - 19, v + 22))
    for n, (u, v) in sorted(at.items(), key=lambda t: t[1][1]): pin(s, u, v)
    py = y + HEAD; panel(s, PX, py, PW, (len(C) + 1) * ROW); city_rows(s, C, PX, py, PW, 'Add a city')
    b = X + PW + 10 + 10; primary_button(s, 'Show on map', b, y + H - 60, RIGHT - 10 - b); return y + H, py, pr


def done(s, name, dot=None, fade=(762, 789)):
    fade_bottom(s, *fade); chrome(s, 1, dot); save(s, OUT + name)


# ---- the United States, by state ----------------------------------------------------
from b_country_stack_3 import SN, FIPS
FIPS = {k: str(v).zfill(2) for k, v in FIPS.items()}
LOWER = [f for f in states() if f not in ('02', '15', '60', '66', '69', '72', '78')]
US = {}
for _q in tile_cities('united_states'): US.setdefault(_q['state'], []).append(_q)
SY = {k: max(max(q['years']) for q in v) for k, v in US.items()}
STATES = sorted(US, key=lambda k: (k != 'IL', -SY[k], -len(US[k]), SN[k])); assert len(STATES) == 23
MUTED = 0xFF000000 | sum(int(round(float(v) * 255)) << k for v, k in zip(MT.slate(), (16, 8, 0)))      # a state you have not been to, where it is drawn flat (Alaska and Hawaii in their corner)
ncity = lambda n: f"{n} {'city' if n == 1 else 'cities'}"


def geo(fips, pr):
    p = skia.Path(); p.setFillType(skia.PathFillType.kEvenOdd)
    for poly in states()[fips]:
        for r in poly:
            if len(r) < 9 and len(states()[fips]) > 3: continue
            a, b = pr(r[:, 1], r[:, 0]); p.addPoly([skia.Point(float(u), float(v)) for u, v in zip(a, b)], True)
    return p


def state_mark(s, k, cx, cy, col=CORAL, area=430, most=29):
    """A state's own shape, sized by area so that Texas and Illinois weigh the same."""
    rings, _, (w, h) = state_shape(FIPS[k], []); r = max(rings, key=lambda q: abs(np.dot(q[:, 0], np.roll(q[:, 1], 1)) - np.dot(q[:, 1], np.roll(q[:, 0], 1))))
    a = sum(abs(np.dot(q[:, 0], np.roll(q[:, 1], 1)) - np.dot(q[:, 1], np.roll(q[:, 0], 1))) / 2 for q in rings); z = min((area / a) ** .5, most / w, most / h)
    s.c.drawPath(shape(rings, cx, cy, z), paint(col)); s.changed()


def state_row(s, k, x, y, w, open_=False, line=True):
    """Shape, name, how many cities, year, and an arrow down: it unfolds in place."""
    if line: hairline(s, x + 52, x + w - 14, y)
    c = y + ROW / 2; state_mark(s, k, x + 29, c); put(s, SN[k], x + 52, c + 6, 'body', strong=open_)
    put(s, ncity(len(US[k])), x + w - 86, c + 5.4, 'caption', QUIET, 'right')
    if k == 'IL': icon(s, 'house', x + w - 53, c, 18, WHITE, weight='fill'); s.changed()
    else: put(s, SY[k], x + w - 37, c + 5.4, 'caption', QUIET, 'right')
    chevron(s, x + w - 20, c, -90 if open_ else 90, col=WHITE if open_ else T.rgba(WHITE, .62))


def _simple(path, tol, least):
    """An outline without specks and hair: rings smaller than `least` square points go, points closer than `tol` are merged."""
    out = skia.Path(); ring = []
    def end():
        if len(ring) > 3:
            r = np.array(ring); keep = [r[0]]
            for q in r[1:]:
                if np.hypot(*(q - keep[-1])) >= tol: keep.append(q)
            r = np.array(keep); area = abs(np.dot(r[:, 0], np.roll(r[:, 1], 1)) - np.dot(r[:, 1], np.roll(r[:, 0], 1))) / 2
            if len(r) > 3 and area > least: out.addPoly([skia.Point(float(a), float(b)) for a, b in r], True)
    for verb, pts in path:
        if verb == skia.Path.kMove_Verb: end(); ring = [(pts[0].x(), pts[0].y())]
        elif verb == skia.Path.kLine_Verb: ring.append((pts[1].x(), pts[1].y()))
    end(); return out


STEP = .74                                                   # beside an opened country with regions, other countries let the sea through a little, so that its own slate reads first
def us_surface(s, x, y, w, h, lat, lon, k, cx, cy, r, shades, key, line=1.6, near=(), calm=None):
    """A piece of the map of the United States with every state's border. shades(img) darkens where words go. Visited states are coral, or only
    the state named by `key`; the rest are slate, with their hills. near, calm: see m_tiles. Returns project."""
    MT._lay(s, MT._cached(('united_states', f'states-{key}-{w:g}x{h:g}', (lat, lon, k, cx, cy), near, calm), lambda: shades(MT._map('united_states', w, h, lat, lon, k, cx, cy, .01, big=True, near=(STEP, *near), calm=calm)[0])), x, y, w, h, r, 0)
    bare = MT._cached(('united_states', f'bare-{w:g}x{h:g}', (lat, lon, k, cx, cy)), lambda: MT._map('united_states', w, h, lat, lon, k, cx, cy, .01, big=True, bare=True)[0])      # the same map all in slate: a state not visited is cut out of it
    m_ = skia.Matrix(); m_.setScale(1 / 3, 1 / 3); m_.postTranslate(x, y); dry = lambda stroke=None: skia.Paint(AntiAlias=True, Shader=bare.makeShader(skia.TileMode.kClamp, skia.TileMode.kClamp, skia.SamplingOptions(skia.FilterMode.kLinear), m_), **(dict(Style=skia.Paint.kStroke_Style, StrokeWidth=stroke) if stroke else {}))
    q = float(np.cos(np.radians(lat))); pr = lambda la, lo: (x + cx + (lo - lon) * q * k, y + cy - (la - lat) * k)
    c = s.c; c.save(); c.clipPath(rrect(x, y, w, h, r), True); P = {f: geo(f, pr) for f in LOWER}; seen = {FIPS[key]} if key != 'all' else {FIPS[a] for a in US}
    us = skia.Path(); us.setFillType(skia.PathFillType.kEvenOdd)
    for poly in MT._own('united_states'):
        a, b = pr(poly[0][:, 1], poly[0][:, 0]); us.addPoly([skia.Point(float(u), float(v)) for u, v in zip(a, b)], True)
    whole = None
    for q_ in P.values(): whole = q_ if whole is None else (skia.Op(whole, q_, skia.PathOp.kUnion_PathOp) or whole)
    if key == 'all': lakes = skia.Op(us, whole, skia.PathOp.kDifference_PathOp); c.drawPath(lakes, paint(0xFF14579F)); c.drawPath(lakes, paint(0xFF14579F, stroke=.8))
    for f, q_ in P.items():
        if f not in seen: c.drawPath(q_, dry()); c.drawPath(q_, dry(.8))
    for f, q_ in P.items(): c.drawPath(q_, paint(WHITE, .34 if key == 'all' else .26, stroke=.7))
    for f, q_ in P.items():
        if f in seen: c.drawPath(_simple(q_, 1.0, 6), paint(WHITE, .95, stroke=1.1 if key == 'all' else 1.9))
    if key == 'all': c.drawPath(_simple(whole, 1.5, 10), paint(WHITE, stroke=line))
    c.restore(); s.changed(); return pr


NAVY = MT._rgb(MT.SEA)


def us_map(s, y, h, box):
    """The opened card's surface: the 48 states, visited in coral, the rest muted."""
    lat, lon = 37.0, -95.8; q = np.cos(np.radians(lat)); k = float((box[2] - box[0]) / (57.8 * q))
    def shades(img): py = (np.arange(img.shape[0]) + .5) / 3; t = (MT._ramp(py, 52, 96) * .72)[:, None, None]; return img * (1 - t) + NAVY * t
    return us_surface(s, X, y, W, h, lat, lon, round(k, 3), (box[0] + box[2]) / 2, (box[1] + box[3]) / 2, RADIUS.card, shades, 'all')
