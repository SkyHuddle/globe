"""Shared by the three map concept screens (c_map_1..3): cached globe pictures, markers, places."""
import sys; sys.path.insert(0, '/home/user/v2'); sys.path.insert(0, '/home/user/v2/stickers9')
import hashlib, os
import numpy as np, skia
from kit import *
from kit import nav, nav3, nav5
from kit.nav4 import add_button4
from kit.text import measure
from scenes.globe4b import Globe, STATES
from scenes.world_data import cities, COUNTRIES
from screens.r3_01_map import marker

OUT = '/mnt/project-files/mockups/v4/map/'; SCRATCH = '/home/user/v2/out/v4/map/'
INK = 0xFF14110A
COL = dict(NA=0xFFFF6A5A, SA=0xFF34D17F, EU=0xFFFFC53D, AF=0xFFFF9A3D, AS=0xFF9B8CFF, OC=0xFFFF7AB8)
CITIES = cities(); NAME = {k: n for k, n, _ in COUNTRIES}; YEAR = {k: y for k, _, y in COUNTRIES}


def planet(camera, visited, states):
    g = Globe(1206, 2622, **camera)
    f = SCRATCH + 'g-' + hashlib.md5(repr((sorted(camera.items()), sorted(visited), sorted(states))).encode()).hexdigest()[:10] + '.npy'
    if not os.path.exists(f): np.save(f, g.render(list(visited), list(states)))
    return g, np.load(f)


def counts(s, vals, y=98, step=116):
    for i, (n, word) in enumerate(zip(vals, ('countries', 'states', 'cities'))):
        x = 201 + (i - 1) * step
        text(s, str(n), x, y, size=44, width='semiexpanded', weight='bold', tracking_em=-.025, align='center')
        text(s, word, x, y + 20, size=16, width='semiexpanded', weight='semibold', tracking_em=-.005, align='center')


def sticker(s, key, cx, cy, size, rot=0):
    """A vinyl sticker, drawn once at 3x into the scratch folder."""
    f = SCRATCH + f'v-{key}-{size}.png'; pad = size * 1.5
    if not os.path.exists(f):
        import vinyl
        n = int(pad * 3); surf = skia.Surface(n, n); c = surf.getCanvas(); c.clear(0); c.scale(3, 3); vinyl.draw(c, key, pad / 2, pad / 2, size)
        surf.makeImageSnapshot().save(f, skia.kPNG)
    im = skia.Image.open(f); c = s.c; c.save(); c.translate(cx, cy); c.rotate(rot)
    c.drawImageRect(im, skia.Rect.MakeXYWH(-pad / 2, -pad / 2, pad, pad), skia.SamplingOptions(skia.CubicResampler.Mitchell())); c.restore()
