"""12 One country, one city. The map stands on top, as in Canada, with one line of rows under it. Below it the next country's place is kept ready: a tile that is
only its dashed line, with the empty outline of a sticker and a plus where every tile has its sticker."""
from q_places_list_common import *
import q_places_open_common as O
import c_passport_common as PC                               # outline_of: a sticker's own cut line
MAP_H, LIST_Y, MID = 424, 384, 232                           # the map's picture, where the rows begin, and the middle of the country, from the card's top


# ---- the ground, seen from so near ---------------------------------------------------------
def _noise(x, y, seed):
    """Smooth gradient noise, about -1..1, one cell to a unit."""
    r = np.random.default_rng(seed); G = r.random((64, 64)) * 2 * np.pi; X_, Y_ = np.floor(x).astype(int), np.floor(y).astype(int); u, v = x - X_, y - Y_; q = lambda t: t * t * t * (t * (6 * t - 15) + 10)
    g = lambda i, j: (lambda a: np.cos(a) * (u - i) + np.sin(a) * (v - j))(G[(Y_ + j) % 64, (X_ + i) % 64]); a, b = q(u), q(v); return ((g(0, 0) * (1 - a) + g(1, 0) * a) * (1 - b) + (g(0, 1) * (1 - a) + g(1, 1) * a) * b) * 1.5


def _ridges(la, lo):
    """Hills finer than the globe's height map holds (one of its cells is 4 points here): ridges that branch into smaller ones."""
    x, y = lo * .77 * 1.9, la * 1.9; wx, wy = _noise(x * .7 + 5, y * .7, 21) * .22, _noise(x * .7, y * .7 + 9, 22) * .22; h, a, f = 0, 1., 1.
    for n in range(5): h = h + a * (1 - np.sqrt(_noise((x + wx) * f + 3 * n, (y + wy) * f, 31 + n) ** 2 + .02) * 2); a *= .56; f *= 2.07
    return h


def near_ground(make):
    """Runs `make` with the height map's own hills carried on into small ones, high where it is steep and quiet where it is flat, so that land has its relief here as on a tile."""
    smp, T_ = MT._relief(); was = MT._relief, MT.hills; gain = [None]
    def sample(a, la, lo):
        v = smp(a, la, lo)
        if a is T_['tex']: return v * .5
        ge, gn = smp(T_['ge'], la, lo), smp(T_['gn'], la, lo); steep = np.hypot(ge, gn); k = np.clip(steep / (1e-6 + np.percentile(steep, 80)), .22, 1.5) * np.percentile(steep, 80)
        e = .004; d = (_ridges(la, lo + e) - _ridges(la, lo)) if a is T_['ge'] else (_ridges(la + e, lo) - _ridges(la, lo)); return v * .9 + k * d / e * .185
    MT._relief, MT.hills = (lambda: (sample, T_)), (lambda k: 1.)
    try: return make()
    finally: MT._relief, MT.hills = was


def map_on_top(s, country, y, lat, lon, k, C, facts, cx=W / 2, pinh=26):
    """A small country opened with its map on top: for one or two cities, where rows at the left would leave half the card empty. Its neighbours keep their own coast and
    hills, and melt into the sea under the head and before the rows, as round Canada."""
    h = LIST_Y + (len(C) + 1) * O.ROW + 8; O.us_ground(s, y, h); near, calm = (('y', 40, 92), ('y', LIST_Y - 6, LIST_Y - 74)), (('y', LIST_Y - 2, LIST_Y - 56),); args = (lat, lon, k, cx, MID, 3.0)
    def make():
        now = MT.world; MT.world = Q._fine_world
        try: return near_ground(lambda: MT._map_shut(country, W, MAP_H, *args, big=True, near=near, calm=calm)[0])
        finally: MT.world = now
    im = MT._cached((country, 'top', args, near, 'ridges5'), make); card = rrect(X, y, W, h, RADIUS.card); c = s.c
    c.save(); c.clipPath(card, True); c.drawImageRect(im, skia.Rect.MakeXYWH(X, y, W, MAP_H), skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(AntiAlias=True)); c.drawPath(card, paint(WHITE, .16, stroke=1.4)); c.restore(); s.changed()
    for q in C: pin(s, X + cx + (q['lon'] - lon) * float(np.cos(np.radians(lat))) * k, y + MID - (q['lat'] - lat) * k, pinh)
    head(s, country, y, facts); O.city_rows(s, C, O.TXT, y + LIST_Y, O.END + 4); O.globe_button(s, y + LIST_Y); return y + h


def next_place(s, y, words, h=BAR_H):
    """The tile that is not there yet, as high as a tile and laid out like one: the empty outline of a sticker with a plus, and the words where a name stands. All of it opens Add a place."""
    c = s.c; d = lambda al, w: (lambda p: (p.setPathEffect(skia.DashPathEffect.Make([6, 4.6], 0)), p)[1])(paint(WHITE, al, stroke=w)); m = y + h / 2
    c.drawPath(rrect(X, y, W, h, RADIUS.card), paint(MT_SEA, .34)); c.drawPath(rrect(X + .8, y + .8, W - 1.6, h - 1.6, RADIUS.card - .8), d(.42, 1.6))
    p = PC.outline_of('iceland', 60); c.save(); c.translate(X + SX, m); c.rotate(-4); c.drawPath(p, paint(WHITE, .07)); c.drawPath(p, d(.80, 1.8)); c.restore(); s.changed()
    icon(s, 'plus', X + SX, m + 3, 22, WHITE, weight='bold'); s.changed(); put(s, words, X + TX, m + 6.6, 'body', strong=True)


MT_SEA = 0xFF000000 | int(MT.SEA[1:], 16)
if __name__ == '__main__':
    O.fine(); s = base(); header(s, None, '1 country · 1 city'); C = [dict(q, years=[2025]) for q in tile_cities('portugal') if q['name'] == 'Lisbon']
    b = map_on_top(s, 'portugal', 140, 39.56, -7.86, 44, C, '1 city · Dec 2025', cx=226); print('card ends', b)
    next_place(s, b + GAP, 'Where else have you been?'); done(s, '12-one-country.png')
