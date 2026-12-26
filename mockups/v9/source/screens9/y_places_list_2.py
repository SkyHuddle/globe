"""04 Places, searching for "ba". The field from x_shared; the typed letters bold, the rest medium."""
from y_places_list_common import *
from w_places_list_2 import hit, Q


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
    for k in N: bar(s, k, y, chevron='right'); y += TILE_H
    y += 5; rh = 48; FRAMING['united_states'].update(k=2.0, lat=37.3)            # a small map is centred on the country, the wide bar is not
    for j, q in enumerate(C):
        k = KEY[q['country']]; m = y + rh / 2
        if j: hairline(s, 110, 370, y)
        pr = tile(s, k, 32, m - 20, 64, 40, radius=RADIUS.tile); pin(s, *pr(q['lat'], q['lon']), 13); marked(s, q['name'], 110, m - 2.6)
        put(s, f"{STATE[q['state']] if q['state'] else tile_name(k)} · {max(q['years'])}", 110, m + 15.6, 'caption', TEXT_2); chevron(s, 362, m, size=13); y += rh
    hairline(s, 110, 370, y); m = y + 24; icon(s, 'plus', 64, m, 20, WHITE, weight='bold'); put(s, 'Not here? Add a new place', 110, m + 6, 'body'); print('ends', y + rh, 'keyboard 576')
    keyboard(s); save(s, OUT + '04-search.png')
