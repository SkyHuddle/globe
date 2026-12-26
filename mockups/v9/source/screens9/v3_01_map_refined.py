"""Version 3, the Map screen, refined.  python3 /home/user/v2/screens9/v3_01_map_refined.py [out.png]"""
import sys; sys.path.insert(0, '/home/user/v2')
import os
import numpy as np
from kit import *
from kit import nav3
from kit.nav3b import improved_add_button
import stickers
from scenes.globe4b import Globe, MAP, STATES, pin
from scenes.world_data import cities, city, COUNTRIES

OUT = '/home/user/v2/out/v9/v3/01-map.png'
CAMERA = dict(cx=640, cy=1602, radius=1112, lat0=32.5, lon0=-72, roll_deg=34.5)
# sticker, city, offset of the sticker's centre from its place, size, tilt (points, degrees)
STICKERS = [('reykjavik', 'Reykjavík', (28, 47), 64, 5), ('lisbon', 'Lisbon', (-54, 42), 74, -6),
            ('new_york', 'New York', (60, 32), 66, 4), ('mexico_city', 'Mexico City', (-22, 62), 68, 5)]
# the places that keep a pin at this zoom: about 17 pt apart or more, inside their state or country, never on a border
PINS = ('Chicago|Boston|Cleveland|Minneapolis|St. Louis|Nashville|Savannah|Miami|New Orleans|Austin|Denver|Salt Lake City|Tucson|Montréal|Halifax|Tulum|Sayulita|'
        'San José|Nassau|Cartagena|Bogotá|Lima|Cusco|London|Edinburgh|Paris|Berlin|Rome|Athens|Barcelona|Fes').split('|')


def counts(s, chevron=False):
    """19 countries, 23 states. Tappable as one: they open the Passport tab."""
    n = dict(size=54, width='semiexpanded', weight='bold', tracking_em=-.025); w = dict(size=19, width='semiexpanded', weight='semibold', tracking_em=-.005); x = 16
    for v, word in (('19', 'countries'), ('23', 'states')):
        a = text(s, v, x, 113, **n); b = text(s, word, x, 137, **w)
        print(word, 'contrast', round(contrast_ratio(s, x + max(a, b) + 5, 72, 5, 66), 1)); x += max(a, b) + 26
    if chevron: icon(s, 'caret-right', x - 26 + 16, 105, 15, T.rgba(T.WHITE, .85))


def place_stickers(s, g, items=STICKERS):
    P = lambda name: [v / 3 for v in g.project(city(name)['lat'], city(name)['lon'])[:2]]
    for key, name, (dx, dy), size, tilt in items:                       # hairline, then the place's own pin, then the sticker over the line's end
        x, y = P(name)
        s.c.drawLine(x, y + .8, x + dx, y + dy + .8, paint(T.BLACK, .35, stroke=2.2, blur=1.0)); s.c.drawLine(x, y, x + dx, y + dy, paint(T.WHITE, stroke=1.5))
        pin(s.c, x, y, 4.2, .85)
    for key, name, (dx, dy), size, tilt in items:
        x, y = P(name); q = size / .86                              # drawn at twice the size and scaled down: cleaner edges
        im = stickers.image(key, int(round(q * 6)), tilt_deg=tilt, as_array=False)
        s.c.drawImageRect(im, skia.Rect.MakeXYWH(x + dx - q / 2, y + dy - q / 2, q, q), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), paint())


def base(camera=CAMERA, cache=None, items=STICKERS):
    g = Globe(1206, 2622, **camera); placed = {i[1] for i in items}; pins = []
    for c in cities():
        if c['name'] in PINS and c['name'] not in placed:              # places with a sticker draw their own pin
            x, y, vis, z = g.project(c['lat'], c['lon'])
            if vis: pins.append(dict(c, x=x, y=y, z=z))
    print(len(pins) + len(placed), 'pins')
    if cache and os.path.exists(cache): px = np.load(cache)
    else:
        px = g.render([k for k, *_ in COUNTRIES], STATES)
        if cache: np.save(cache, px)
    return g, g.draw_pins(px, pins)


def main(out=OUT, cache=None, items=STICKERS, chevron=False):
    s = Screen(); g, px = base(cache=cache, items=items); s.blit(px, 0, 0)
    place_stickers(s, g, items)
    counts(s, chevron)
    nav3.tab_bar3(s, 0); improved_add_button(s); nav3.report()
    status_bar(s); home_indicator(s); print(s.save(out)); return s


if __name__ == '__main__':
    main(*sys.argv[1:])
