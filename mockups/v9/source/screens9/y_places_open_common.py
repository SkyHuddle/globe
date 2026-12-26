"""The Places screens with something open (02, 03, 08, 09, 09b, 10, 11, and the one-country page 07), final pass.
One way for every opened card: the closed bar as its head, rows straight on the card's own navy, the map at the right running into it.
No list box inside the card, so an opened state is the only box in a box: 12 inside 28."""
from scipy import ndimage as ndi
from w_places_open_common import _simple
from y_places_common import *
import y_places_common as Y
from passport.util import _area
from w_places_open_common import STATES                       # latest first, home on top (another list of the same name comes in with the kit)
TXT = X + 20                                                 # where words start in an opened card


def newscreen(): s = Screen(); ground(s); return s


def fine():
    """The 1:10m coast (with the same light clean-up) for Portugal, Spain and Britain where a map is shown large."""
    from passport.util import topo, ROOT
    big = topo(f'{ROOT}/node_modules/world-atlas/countries-10m.json', 'countries'); old = MT.world(); new = dict(old)
    for i in ('620', '724', '826', '372', '504'): new[i] = big[i]
    MT.world = lambda: new; smp, T_ = MT._relief()           # and quieter ground: at this size the height map's own shading reads as a smudge
    MT._relief = lambda: (lambda a, la, lo: smp(a, la, lo) * (.32 if a is T_['tex'] else 1), T_)


def country_card(s, country, y, C, facts, h=None, box=None, full=182, clear=207, show=True, more=False, pinh=17, tag='', button=None):
    """An opened country at y. Returns (bottom, first row's y, project)."""
    H = h or HEAD + (len(C) + 1) * ROW + 8; box = box or (X + 174 + 12, HEAD + 12, W - 12, H - 70)
    c0 = MT._cached
    if tag: MT._cached = lambda key, make: c0((key[0], key[1] + tag, *key[2:]), make)
    pr = tile_open(s, country, X, y, W, H, pins=False, box=box); MT._cached = c0
    Y._quiet_left(s, X, y, W, H, RADIUS.card, full, clear, .94)
    P = {q['name']: pr(q['lat'], q['lon']) for q in C}
    for n, (u, v) in sorted(P.items(), key=lambda t: t[1][1]): pin(s, u, v, pinh)
    head(s, country, y, facts, more); city_rows(s, C, TXT, y + HEAD, X + 184)
    if show: b = X + 204; quiet_button(s, 'Show on map', b, y + H - 60, RIGHT - 10 - b)
    return y + H, y + HEAD, P


UK_FACTS = '{} cities · 2016 to 2026'
def uk_page(C, more=False, brazil=True):
    s = newscreen(); n = ORDER.index('united_kingdom'); bar(s, ORDER[n - 1], Y0); y = Y0 + TILE_H + TILE_GAP
    b, py, P = country_card(s, 'united_kingdom', y, C, UK_FACTS.format(len(C)), more=more)
    bar(s, ORDER[n + 1], b + TILE_GAP); bar(s, ORDER[n + 2], b + 2 * TILE_GAP + TILE_H); return s, y, b, py, P


UK = by_latest(tile_cities('united_kingdom')); assert len(UK) == 8


def finish(s, name, fade=(762, 789)): fade_bottom(s, *fade); chrome(s, 1); save(s, OUT + name)


# ---- the United States -------------------------------------------------------------
MARK, NAME_X = X + 26, X + 54                                # a state's shape (centre) and where its name starts
END = RIGHT - 24                                             # every arrow under the head's arrow


def state_line(s, k, y, open_=False, line=True):
    if line: hairline(s, NAME_X, END + 6, y)
    c = y + ROW / 2; state_mark(s, k, MARK, c); put(s, SN[k], NAME_X, c + 6, 'body', strong=open_); put(s, ncity(len(US[k])), END - 66, c + 5.4, 'caption', QUIET, 'right')
    if k == 'IL': icon(s, 'house', END - 35, c, 18, WHITE, weight='fill'); s.changed()
    else: fig(s, SY[k], END - 17, c + 5.4)
    chevron(s, END, c, -90 if open_ else 90, col=WHITE)


def us_ground(s, y, h=900): s.c.drawPath(rrect(X, y, W, h, RADIUS.card), paint(NAVY_CARD)); s.changed()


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


def us_top(s, y, h=290):
    """The 48 states whole and crisp; the sea and the neighbours behind them sink into the card's own navy before the list begins."""
    lat, lon = 37.0, -95.8; k = round(float(334 / (57.8 * np.cos(np.radians(lat)))), 3); n = MT._rgb('#%06X' % (NAVY_CARD & 0xFFFFFF)); c0 = MT._cached
    def shades(img):
        py = (np.arange(img.shape[0]) + .5) / 3; px = (np.arange(img.shape[1]) + .5) / 3; a = MT._ramp(py, 52, 100) * .76; q = np.clip((py[:, None] - 190 - 40 * np.clip((px[None] - 120) / 120, 0, 1)) / 44, 0, 1); b = q * q * (3 - 2 * q)
        own = ndi.gaussian_filter(((img[..., 0] - img[..., 1] > .22) & (img[..., 0] > .5)).astype(np.float32), 1.2); t = np.maximum(a[:, None], b * (1 - own))[..., None]; return img * (1 - t) + n * t
    MT._cached = lambda key, make: c0((key[0], key[1] + '-y4', *key[2:]), make)
    s.c.save(); s.c.clipRect(skia.Rect.MakeLTRB(X + 1, y, RIGHT - 1, y + h - 2))
    us_surface(s, X, y, W, h, lat, lon, k, 185, 173, 0, shades, 'all'); s.c.restore(); MT._cached = c0
