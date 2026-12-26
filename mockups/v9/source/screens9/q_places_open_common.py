"""BEST round: tiles 88 high without arrows, regions for Canada and Australia. A copy of y_places_open_common, adapted.
The Places screens with something open.
One way for every opened card: the closed bar as its head, rows straight on the sea, the map at the right. v9: the whole card is one bright sea (no navy veil),
the neighbours' land melts into it before the words, and "Show on map" is the small round globe in the map's corner (q_places_kit.globe_button).
No list box inside the card, so an opened state is the only box in a box: 12 inside 28."""
from scipy import ndimage as ndi
from w_places_open_common import _simple
from q_places_common import *
import y_places_common as Y, q_places_common as Q, q_places_regions as R
from q_places_kit import *                                    # the round globe button, the city sheet, the swipe
from passport.util import _area
from w_places_open_common import STATES, Y0, ROW, by_latest, us_surface, SN, US, SY, state_mark, ncity, chevron, QUIET, CORAL, ORDER   # latest first, home on top (another list of the same name comes in with the kit)
HEAD, TILE_H, TILE_GAP, MUTED = BAR_H, BAR_H, GAP, WO.MUTED
Y0 = 110                                                     # the first tile under the scrolled header: 8 clear, like the gap between tiles
TXT = X + 16                                                 # where words start in an opened card


def newscreen(): s = Screen(); ground(s); return s


def fine():
    """The 1:10m coast (with the same light clean-up) for Portugal, Spain and Britain where a map is shown large."""
    MT.world = Q._fine_world; smp, T_ = MT._relief()           # and quieter ground: at this size the height map's own shading reads as a smudge
    MT._relief = lambda: (lambda a, la, lo: smp(a, la, lo) * (.32 if a is T_['tex'] else 1), T_)


def city_rows(s, C, x, y, x1, add='Add a city'):
    """y_places_common's rows with the year on the name's own baseline. x is where names start, x1 the arrow's right edge."""
    for j, q in enumerate(C):
        yy = y + j * ROW
        if j: hairline(s, x, x1, yy)
        put(s, q['name'], x, yy + 28, 'body'); chevron(s, x1 - 4, yy + 22, size=11); fig(s, max(q['years']), x1 - 15, yy + 28)
    if add: yy = y + len(C) * ROW; hairline(s, x, x1, yy); icon(s, 'plus', x + 7, yy + 22, 15, WHITE, weight='bold'); put(s, add, x + 23, yy + 28, 'body')


def country_card(s, country, y, C, facts, h=None, box=None, full=182, clear=207, show=True, more=False, pinh=18, tag='', button=None):
    """An opened country at y. Returns (bottom, first row's y, project). show: the round globe button, "Show on map". full, clear: between them the neighbours'
    land begins to come in, right of the rows (clear is where it is half there)."""
    H = h or HEAD + (len(C) + 1) * ROW + 8; box = box or (X + 174 + 12, HEAD + 12, W - 12, HEAD + (len(tile_cities(country)) + 1) * ROW + 8 - 70)      # tied to the top: a city removed does not move the land
    c0 = MT._cached
    if tag: MT._cached = lambda key, make: c0((key[0], key[1] + tag, *key[2:]), make)
    pr = tile_open(s, country, X, y, W, H, pins=False, box=box, near=(('x', full - 4, clear + 45), ('y', 40, 120))); MT._cached = c0
    P = {q['name']: pr(q['lat'], q['lon']) for q in C}
    stand(s, [(float(u), float(v)) for u, v in P.values()], pinh)
    head(s, country, y, facts, more); city_rows(s, C, TXT, y + HEAD, X + 184)
    if show: globe_button(s, y + H)
    return y + H, y + HEAD, P


UK_FACTS = '{} cities · 2016 to 2026'
def uk_page(C, more=False, brazil=True, up=0):
    s = newscreen(); n = ORDER.index('united_kingdom'); bar(s, ORDER[n - 1], Y0 - up); y = Y0 - up + TILE_H + TILE_GAP      # up: how far the list is scrolled on
    b, py, P = country_card(s, 'united_kingdom', y, C, UK_FACTS.format(len(C)), more=more, pinh=16)
    bar(s, ORDER[n + 1], b + TILE_GAP); bar(s, ORDER[n + 2], b + 2 * TILE_GAP + TILE_H); return s, y, b, py, P


UK = by_latest(tile_cities('united_kingdom')); assert len(UK) == 8


def finish(s, name, fade=(762, 789)): fade_bottom(s, *fade); chrome(s, 1); save(s, OUT + name)


# ---- the United States -------------------------------------------------------------
MARK, NAME_X = X + 28, X + 54                                # a state's shape (centre) and where its name starts
END = Q.ARROW                                             # every arrow under the head's arrow


def state_line(s, k, y, open_=False, line=True):
    if line: hairline(s, NAME_X, END + 6, y)
    c = y + ROW / 2; state_mark(s, k, MARK, c, most=24); put(s, SN[k], NAME_X, c + 6, 'body', strong=open_); put(s, ncity(len(US[k])), END - 66, c + 6, 'caption', QUIET, 'right')
    if k == 'IL': icon(s, 'house', END - 35, c, 18, WHITE, weight='fill'); s.changed()
    else: fig(s, SY[k], END - 17, c + 6)
    chevron(s, END, c, -90 if open_ else 90, col=WHITE)


def us_ground(s, y, h=900): Q.sea_card(s, y, h)                # the ground of any opened card with regions: plain sea


def edge(s, y, h=900):
    """An opened card's fine outline, inside its edge, as on a closed tile."""
    p = rrect(X, y, W, h, RADIUS.card); s.c.save(); s.c.clipPath(p, True); s.c.drawPath(p, paint(WHITE, .16, stroke=1.4)); s.c.restore(); s.changed()


def outline(fips, pr, shift=0):
    p = skia.Path(); p.setFillType(skia.PathFillType.kEvenOdd); P = states()[fips]; m = max(_area(q[0]) for q in P)
    for q in P:
        if _area(q[0]) < m * .004 or q[0][:, 0].mean() > 0 or (fips == '15' and q[0][:, 0].mean() < -161): continue
        a, b = pr(q[0][:, 1], q[0][:, 0]); p.addPoly([skia.Point(float(u), float(v)) for u, v in zip(a, b)], True)
    return p


def far_states(s, x, y):
    """Alaska and Hawaii at a scale of their own, lower left of the 48."""
    for f, k, lat, lon, z, cx, cy in (('02', 'AK', 63.2, -152, 1.62, 27, 20), ('15', 'HI', 20.6, -157.3, 5.4, 78, 31)):
        q = np.cos(np.radians(lat)); pr = lambda la, lo: (x + cx + (lo - lon) * q * z, y + cy - (la - lat) * z); p = outline(f, pr); on = k in US
        s.c.drawPath(p, paint(CORAL if on else MUTED)); s.c.drawPath(_simple(p, .9, 1.2), paint(WHITE, .95 if on else .55, stroke=1.1 if on else .8))
    s.changed()


def us_top(s, y, h=300):
    """The 48 states whole and crisp; Canada and Mexico behind them melt into the sea under the head and before the list."""
    lat, lon = 37.0, -95.8; k = round(float(334 / (57.8 * np.cos(np.radians(lat)))), 3)
    s.c.save(); s.c.clipRect(skia.Rect.MakeLTRB(X + 1, y, RIGHT - 1, y + h - 2))
    us_surface(s, X, y, W, h, lat, lon, k, 185, 173, 0, lambda img: img, 'all', near=(('y', 52, 112), ('y', 236, 176)), calm=(('y', h - 4, h - 50),)); s.c.restore()


# ---- any country with regions -------------------------------------------------------
def count_line(s, n, of, kind, x, y):
    """The one count that lives only here: "5 of 13 provinces and territories"."""
    w = put(s, f'{n} of {of}', x, y, 'row'); put(s, kind, x + w + 7, y, 'caption', T.rgba(WHITE, .84))


def region_line(s, country, k, y, names, year, h=52, open_=False, line=True):
    """Shape, name and its cities underneath, the last year, an arrow that unfolds it in place."""
    if line: hairline(s, NAME_X, END + 6, y)
    c = y + h / 2; R.region_mark(s, country, k, MARK, c, most=24); two = names and not open_
    put(s, R.C[country]['names'][k], NAME_X, c - 3 if two else c + 6, 'body', strong=open_)
    if two: put(s, names, NAME_X, c + 15.5, 'caption', T.rgba(WHITE, .74))
    if year: fig(s, year, END - 17, c + 6)
    chevron(s, END, c, -90 if open_ else 90, col=WHITE)


def region_page(s, country, y, box, h, been, facts, ends, key='', edge=1.1, bottom=None):
    """The card's ground with its map: one sea from end to end; the neighbours melt into it under the head and before the list, the pale shore before the list."""
    us_ground(s, y, bottom or 900); pr, back, k = R.fit(country, box); a, b = ends; near, calm = (('y', 44, 104), ('y', b, a)), (('y', b, a),)
    im = MT._cached((country, f'page{key}{box}{ends}{edge}{h}', (), near), lambda: R.surface(country, W, h, pr, back, been, None, edge=edge, near=near, calm=calm)); c = s.c; card = rrect(X, y, W, bottom or 900, RADIUS.card)
    c.save(); c.clipPath(card, True); c.drawImageRect(im, skia.Rect.MakeXYWH(X, y, W, h), skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(AntiAlias=True)); c.drawPath(card, paint(WHITE, .16, stroke=1.4)); c.restore(); s.changed()
    head(s, country, y, facts); return lambda la, lo: tuple(float(v) + d for v, d in zip(pr(la, lo), (X, y)))


LIFT = '#1F5496'                                             # an unfolded region's box: the same sea, one step lighter
def region_open(s, country, k, y, cities_, box, year=None, add='Add a city', right=None):
    """One region unfolded: its row, its cities and a close map of it share one inset box, as California has. box is where the region sits in it."""
    gx, gw = X + 6, W - 12; n = len(cities_) + 1; h = ROW * (n + 1) + 6; lift = MT._rgb(LIFT); pr, back, z = R.fit(country, box, only=(k,), least=1)
    def shades(img):                                         # the region itself stays whole; only what lies round it dissolves into the box
        px = (np.arange(img.shape[1]) + .5) / 3; q = (np.arange(img.shape[0]) + .5) / 3; own = ndi.gaussian_filter(ndi.maximum_filter(((img[..., 0] > .8) & (img[..., 0] - img[..., 1] > .3)).astype(np.float32), 7), 1.2)
        a = np.maximum(MT._ramp(px, box[0] - 22, box[0] + 62)[None], MT._ramp(q, box[1] - 14, box[1] + 44)[:, None]); t = np.maximum(a, .12) * (1 - own); return img * (1 - t[..., None]) + lift * t[..., None]
    R.show(s, country, f'open{k}{box}b', gx, y, gw, h, lambda: R.surface(country, gw, h, pr, back, (k,), shades, edge=1.2, plain=lift), RADIUS.tile)
    for q in sorted(cities_, key=lambda q: -q['lat']): a, b = pr(q['lat'], q['lon']); pin(s, gx + float(a), y + float(b), 18)
    region_line(s, country, k, y, '', year, h=ROW, open_=True, line=False); cy = y + ROW
    s.c.drawPath(capsule(MARK - 1, cy + 2, 2, (n - .5) * ROW - 2), paint(WHITE, .22)); s.changed()
    for j in range(n): s.c.drawRect(skia.Rect.MakeXYWH(MARK, cy + (j + .5) * ROW - 1, 14, 2), paint(WHITE, .22))
    x1 = gx + box[0] - 18 if right is None else right
    if all(q['years'] for q in cities_): city_rows(s, cities_, NAME_X, cy, x1, add)
    else:
        for j, q in enumerate(cities_):
            yy = cy + j * ROW; put(s, q['name'], NAME_X, yy + 28, 'body'); chevron(s, x1 - 4, yy + 22, size=11); put(s, 'Add date', x1 - 15, yy + 28, 'caption', QUIET, 'right')
        yy = cy + len(cities_) * ROW; hairline(s, NAME_X, x1, yy); icon(s, 'plus', NAME_X + 7, yy + 22, 15, WHITE, weight='bold'); put(s, add, NAME_X + 23, yy + 28, 'body')
    return y + h
