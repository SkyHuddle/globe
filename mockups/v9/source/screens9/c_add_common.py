"""Shared by the 'add a place' concepts (c_add_1, 2, 2b, 3): cached globe pictures, cached vinyl stickers, colours."""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/stickers9']
import hashlib, os
import numpy as np, skia
from scipy import ndimage as ndi
from kit import *
from kit import nav, nav3
from kit.nav import dark_glass
from kit.nav4 import add_button4
from kit.text import measure
from scenes.globe4b import Globe, STATES, _rings
from scenes.world_data import COUNTRIES
from screens.r3_01_map import marker
from screens.r2_04_zoom_country import pin_big

SCRATCH = '/home/user/v2/out/v4/add/'; OUT = '/mnt/project-files/mockups/v4/add/'
hexc = lambda h: 0xFF000000 | int(h[1:], 16)
NA, SA, EU, AF, AS, OC = map(hexc, ('#FF6A5A', '#34D17F', '#FFC53D', '#FF9A3D', '#9B8CFF', '#FF7AB8'))
INK = 0xFF14110A; GROUND = 0xFF0C0D10; TILE = 0xFF23262C; QUIET = 0xFFB4B8C0
BIG = dict(width='semiexpanded', weight='bold')


def globe(camera, visited, states=(), w=1206, h=2622):
    g = Globe(w, h, **camera); f = SCRATCH + 'globe-' + hashlib.md5(repr((sorted(camera.items()), tuple(visited), tuple(states), w, h)).encode()).hexdigest()[:10] + '.npy'
    if os.path.exists(f): return g, np.load(f)
    a = g.render(visited, states); np.save(f, a); return g, a


def sticker(s, key, cx, cy, size, tilt=0):
    f = SCRATCH + f'vinyl-{key}.png'
    if not os.path.exists(f):
        import vinyl
        a = np.zeros((900, 900, 4), np.uint8); q = skia.Surface(a, skia.ColorType.kRGBA_8888_ColorType); c = q.getCanvas(); c.scale(3, 3); vinyl.draw(c, key, 150, 150, 200); q.flushAndSubmit()
        skia.Image.fromarray(a, skia.ColorType.kRGBA_8888_ColorType).save(f)
    im = skia.Image.open(f); k = size / 200
    s.c.save(); s.c.translate(cx, cy); s.c.rotate(tilt); s.c.drawImageRect(im, skia.Rect.MakeXYWH(-150 * k, -150 * k, 300 * k, 300 * k), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)); s.c.restore(); s.changed()


def check(s, cx, cy, r=5.4, color=INK, w=2.6):
    p = skia.Path(); p.moveTo(cx - r, cy + r * .08); p.lineTo(cx - r * .28, cy + r * .78); p.lineTo(cx + r, cy - r * .72); s.c.drawPath(p, paint(color, stroke=w))


def counts(s, values, y=98, step=116):
    for i, (n, word, col) in enumerate(values):
        x = 201 + (i - 1) * step
        text(s, n, x, y, size=44, tracking_em=-.025, align='center', color=col, **BIG)
        text(s, word, x, y + 20, size=16, width='semiexpanded', weight='semibold', tracking_em=-.005, align='center')
