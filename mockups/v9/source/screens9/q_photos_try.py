from q_photos_common import *
from w_places_open_common import pin as wpin
def big(s, k, y, box):
    R = FOUND[k]; h = group_h(len(R)); col = MT.CONTINENT_COLOUR[k]
    c0 = MT._cached; MT._cached = lambda key, make: c0((key[0], key[1] + '-q', *key[2:]), make)
    pr = MT.tile_open(s, k, MARGIN, y, CONTENT_W, h, pins=False, box=box); MT._cached = c0
    YP._quiet_left(s, MARGIN, y, CONTENT_W, h, RADIUS.card, 176, 236, .96)
    at = {q['name']: pr(q['lat'], q['lon']) for q in MT.tile_cities(k)}
    for u, v in sorted((at[r[0]] for r in R), key=lambda t: t[1]): wpin(s, u, v, 21)
    MT.sticker(s, k, MARGIN + 48, y + 39, 66); put(s, MT.tile_name(k), NX, y + 35, 'row'); put(s, f'{len(R)} cities', NX, y + 57, 'caption')
    tick_disc(s, TICK_X, y + 39, True, col)
    for i, (n, d, p) in enumerate(R):
        yy = y + HEADH + i * ROWH; m = yy + ROWH / 2
        if i: hairline(s, NX, 226, yy)
        photo(s, p, MARGIN + 48 - PH / 2, m - PH / 2, PH); put(s, n, NX, m - 2.6, 'body', strong=True); put(s, d, NX, m + 17.4, 'caption', T.rgba(WHITE, .82))
        s.c.drawCircle(TICK_X, m, 15.5, paint(NAVY)); tick_disc(s, TICK_X, m, True, col)
    return y + h
s = Screen(); ground(s); y = 172
for k, b in (('peru', (226, 20, 330, 278)), ('morocco', (226, 60, 330, 250))): y = big(s, k, y, b) + 10
s.save(TMP + 'try.png')
