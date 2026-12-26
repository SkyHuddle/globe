"""Shared by the three add-a-place screens (v3_03, v3_04, v3_05): cached planet, counts, the wide sunflower glass button."""
import sys; sys.path.insert(0, '/home/user/v2')
import hashlib, os
import numpy as np
import skia
from scipy import ndimage as ndi
from kit import *
from kit import nav
from kit.nav import LUM, _seen
from kit.nav3 import ACCENT, GLYPH
from scenes.globe4b import Globe, STATES, CONTINENT, pick_pins, pin
from scenes.world_data import cities, city, COUNTRIES

INK = 0xFF14110A
KYOTO = (35.01, 135.77)
SCRATCH = '/home/user/v2/out/v3/add/'
hexc = lambda h: 0xFF000000 | int(h[1:], 16)


def planet(camera, gap=100, keep=(), skip=('Kyoto',), only=None, **look):
    """(globe, picture). The bare planet is cached in the scratch folder; pins are drawn on it afresh."""
    g = Globe(1206, 2622, **camera)
    f = SCRATCH + 'planet-' + hashlib.md5(repr((sorted(camera.items()), sorted(look.items()))).encode()).hexdigest()[:8] + '.npy'
    if os.path.exists(f): raw = np.load(f)
    else: raw = g.render([k for k, *_ in COUNTRIES], STATES, **look); np.save(f, raw)
    pins = pick_pins(g, [c for c in cities() if c['name'] not in skip and (only is None or c['name'] in only)], gap=gap, keep=keep)
    return g, (g.draw_pins(raw, pins) if pins else raw.copy())


def counts(s):
    """As on the refined Map screen (screens/v3_01_map_refined.py): 19 countries, 23 states."""
    n = dict(size=54, width='semiexpanded', weight='bold', tracking_em=-.025); w = dict(size=19, width='semiexpanded', weight='semibold', tracking_em=-.005); x = 16
    for v, word in (('19', 'countries'), ('23', 'states')):
        a = text(s, v, x, 113, **n); b = text(s, word, x, 137, **w); _seen(s, word, x + max(a, b) + 5, 72, 5, 66, T.WHITE); x += max(a, b) + 26


def seen(s, what, x, y, w, h, color=T.WHITE):
    _seen(s, what, x, y, w, h, color)


def tinted_capsule(s, x, y, w, h, accent=ACCENT):
    """kit/nav3b.improved_add_button's sunflower glass, stretched into a capsule."""
    S = s.s; arr = s.snapshot(); M = 44; R = h / 2
    x0, y0 = max(int((x - M) * S), 0), max(int((y - M) * S), 0); x1, y1 = min(int((x + w + M) * S), arr.shape[1]), min(int((y + h + M) * S), arr.shape[0])
    back = arr[y0:y1, x0:x1, :3].astype(np.float32) / 255; yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    px, py = (xx + .5) / S - x - w / 2, (yy + .5) / S - y - R; half = w / 2 - R; qx = px - np.clip(px, -half, half)
    f = lambda dy: np.hypot(qx, py - dy) - R
    r = np.maximum(np.hypot(qx, py), 1e-3); nx, ny = qx / r, py / r; depth = R - r; cov = np.clip(depth * S + .5, 0, 1)[..., None]
    a = .30 * np.exp(-np.clip(f(7) + 5, 0, None) ** 2 / (2 * 12.0 ** 2)); b = .20 * np.exp(-np.clip(f(1.6), 0, None) ** 2 / (2 * 2.6 ** 2))
    out = back * ((1 - a) * (1 - b))[..., None]
    lin = back ** 2.2; soft = ndi.gaussian_filter(lin, (11 * S, 11 * S, 0), mode='nearest', truncate=2.5); near = ndi.gaussian_filter(lin, (1.5 * S, 1.5 * S, 0), mode='nearest')
    t = np.clip(1 - depth / 9, 0, 1); bend = (1 - np.sqrt(np.clip(1 - t * t, 0, 1))) * 20; sx, sy = xx - x0 - nx * bend * S, yy - y0 - ny * bend * S
    get = lambda im: np.dstack([ndi.map_coordinates(im[..., k], [sy, sx], order=1, mode='nearest') for k in range(3)]); k = (.7 * t ** 1.5)[..., None]
    g = np.clip(get(soft) * (1 - k) + get(near) * k, 0, None) ** (1 / 2.2); lum = (g @ LUM)[..., None]
    A = np.array([(accent >> q) & 255 for q in (16, 8, 0)], np.float32) / 255; core = cov[..., 0] > .99; mid = float(np.median(lum[core])); v = np.clip(py / h + .5, 0, 1)[..., None]
    body = A * (1 + .45 * np.clip(lum - mid, -.22, .22)) * (1.035 - .10 * v) + (g - lum) * .10
    body = body + (1 - body) * (.14 * np.exp(-((py + R * .62) / (R * .42)) ** 2) * np.clip((half + R * .5 - np.abs(px)) / R, 0, 1))[..., None]
    lit = np.clip(-(nx * .40 + ny * .917), 0, 1); low = np.clip(nx * .25 + ny * .968, 0, 1)
    clear = np.clip(g / np.maximum(g.max(-1, keepdims=True), .22) * .80 + .20, 0, 1)
    thin = (np.clip(1 - depth / 4.6, 0, 1) ** 1.35 * (.16 + .50 * low ** 1.7))[..., None]; body = body * (1 - thin) + clear * thin
    line = np.clip(1.25 - np.abs(depth - .75) / .48, 0, 1); li = line * (.20 + .74 * lit ** 1.2 + .42 * low ** 4) + np.exp(-np.clip(depth - .7, 0, None) / 2.4) * .30 * lit ** 1.8
    body = body + (1 - body) * np.clip(li, 0, .96)[..., None]
    out = out * (1 - cov) + np.clip(body, 0, 1) * cov
    out = out * (1 - np.clip(1 - np.abs(depth + .05) / .42, 0, 1) * .26 * (1 - .7 * lit))[..., None]
    n = np.random.default_rng(7).random(out.shape[:2])[..., None] - .5
    arr[y0:y1, x0:x1, :3] = np.clip(out * 255 + .5 + n * 1.1 * (depth > -43)[..., None], 0, 255).astype(np.uint8); s.changed()
