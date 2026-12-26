"""07 Places, searching for "ba". The field from x_shared; the typed letters bold, the rest medium. The small maps come close: the state or province round the pin,
or the piece of the country round it, so that three American cities are three different pictures."""
from q_places_list_common import *
import q_places_common as Q_
from w_places_list_2 import hit, Q
from x_shared import keyboard
import q_places_regions as R
MW, MH = 64, 40                                              # a small map
CLOSE = dict(Bath=(9.5, 0, 6), Barcelona=(9, -8, 5), Banff=(2.7, -6, 7))      # points to a degree, then the pin's tip from the middle of the picture
AT = {'Sturgeon Bay': (15, -4, 6), 'Santa Barbara': (4.0, -2, 11), 'Green Bay': (7.6, 9, 3)}


def close(s, q, k, x, y):
    """The place and what lies round it; the pin's tip a little under the middle, so that the whole marker is seen. Regions: only the place's own one is lit, as in an unfolded region."""
    name = q['name']; z, dx, dy = (CLOSE | AT)[name]; cx, cy = MW / 2 + dx, MH / 2 + dy; key = q['state'] or R.IN.get(name) if k in ('united_states', 'canada') else None
    if key:
        c = R.C[k]; f, g = R.conic(c['lat0'], c['lon0'], c['p']); u, v = map(float, f(q['lat'], q['lon'])); K = z * 180 / np.pi
        def pr(la, lo): a, b = f(la, lo); return cx + K * (a - u), cy - K * (b - v)
        make = lambda: R.surface(k, MW, MH, pr, lambda a, b: g(u + (a - cx) / K, v - (b - cy) / K), (key,), edge=.9, least=3)
    else: make = lambda: MT._map_shut(k, MW, MH, q['lat'], q['lon'], z, cx, cy, 1.7)[0]
    now = MT.world; MT.world = Q_._fine_world if not key else now
    try: im = MT._cached((k, 'near-' + plain(name).replace(' ', '-'), (MW, MH, z, dx, dy)), make)
    finally: MT.world = now
    MT._lay(s, im, x, y, MW, MH, RADIUS.tile, 0); pin(s, x + cx, y + cy, 15)


def marked(s, t, x, y):
    i = hit(t); st = TYPE['body']
    for p, on in ((t[:i], 0), (t[i:i + len(Q)], 1), (t[i + len(Q):], 0)):
        if p: x += put(s, p, x, y, 'body', WHITE if on else T.rgba(WHITE, .80)) if not on else text(s, p, x, y, color=WHITE, **dict(st, weight='bold')); s.changed()


if __name__ == '__main__':
    s = base(); y = 58; bw = wide('Cancel', 'body', True) + 36      # the same Cancel as in Add a place
    search_field(s, MARGIN, y, CONTENT_W - bw - 8, Q, active=True)
    glass(s, RIGHT - bw, y, bw, 44); put(s, 'Cancel', RIGHT - bw / 2, y + 28.1, 'body', align='center', strong=True)
    N = [k for k in ALL if hit(tile_name(k)) is not None]; C = sorted((q for q in cities() if hit(q['name']) is not None), key=lambda q: (hit(q['name']) > 0, -max(q['years']), q['name']))
    put(s, f"{many(len(N), 'country', 'countries')} · {many(len(C), 'city', 'cities')}", MARGIN, 127, 'caption', TEXT_2); y = 138
    for k in N: bar(s, k, y); y += BAR_H
    y += 4; rh = 47
    for j, q in enumerate(C):
        k = KEY[q['country']]; m = y + rh / 2
        if j: hairline(s, 120, 370, y)
        close(s, q, k, 36, m - 20); marked(s, q['name'], 120, m - 2.6)
        put(s, f"{STATE[q['state']] if q['state'] else tile_name(k)} · {max(q['years'])}", 120, m + 15.6, 'caption', TEXT_2); chevron(s, 362, m, size=13); y += rh
    hairline(s, 120, 370, y); m = y + 24; icon(s, 'plus', 68, m, 20, WHITE, weight='bold'); put(s, 'Not here? Add a new place', 120, m + 6, 'body'); print('ends', y + rh, 'keyboard 576')
    keyboard(s); save(s, OUT + '07-search.png')
