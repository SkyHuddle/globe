"""The ground for Map tab 7: r2_04_zoom_country's drawing of Portugal, in the app's yellow, neighbours quieter.
Coast and borders: Natural Earth 1:10m. Relief: the globe's own height map plus invented fine grain. Rivers: traced by hand, approximate."""
import sys, os; sys.path.insert(0, '/home/user/v2')
import numpy as np, skia
from PIL import Image
from scipy import ndimage as ndi
from kit import *
from kit import nav, nav3
from kit.nav4 import add_button4
from scenes.globe2 import _topo, _polys, EARTH
from scenes.world_data import cities

OUT = '/home/user/v2/out/v9/v3/round2/04-zoom-country.png'
W, H = 1206, 2622; LAT0, LON0, K = 39.42, -7.90, 357.; CL = np.cos(np.radians(LAT0)); CX, CY = 603., 1390.


def P(lat, lon):
    """px. Nearly flat, with a trace of the globe's curve."""
    dx = (np.asarray(lon) - LON0) * np.cos(np.radians(lat)); dy = np.asarray(lat) - LAT0 + .5 * np.radians(dx) * dx * np.sin(np.radians(LAT0)) * 0
    return CX + dx * K, CY - dy * K


RIVERS = [  # lat, lon ; width px at the mouth
    (9, '41.14,-8.67 41.09,-8.42 41.13,-8.1 41.16,-7.79 41.19,-7.54 41.13,-7.2 41.03,-6.93 41.25,-6.6 41.49,-6.27 41.45,-5.95 41.50,-5.7 41.5,-5.0 41.62,-4.7'),
    (14, '38.86,-9.0 38.98,-8.9 39.12,-8.76 39.23,-8.66 39.4,-8.45 39.46,-8.2 39.5,-7.9 39.65,-7.67 39.66,-7.2 39.72,-6.88 39.82,-6.4 39.8,-6.0 39.8,-5.4 39.95,-4.83 39.85,-4.02'),
    (9, '37.17,-7.40 37.45,-7.46 37.64,-7.66 38.0,-7.62 38.25,-7.45 38.5,-7.3 38.88,-6.97 38.91,-6.35 38.98,-5.8 39.12,-5.2 39.1,-4.6'),
    (7, '40.15,-8.86 40.2,-8.43 40.3,-8.15 40.5,-7.75 40.57,-7.45'),
    (10, '36.78,-6.35 37.0,-6.2 37.15,-6.03 37.39,-6.0 37.6,-5.6 37.8,-5.1 37.88,-4.78 38.0,-4.2'),
    (6, '38.45,-8.75 38.37,-8.5 38.1,-8.3 37.85,-8.3'), (6, '41.87,-8.86 42.05,-8.6 42.13,-8.25 42.3,-7.9 42.45,-7.5')]


def rings(iso_num):
    d, arcs = _topo('world-atlas/countries-10m.json')
    return [[np.concatenate([arcs[i] if i >= 0 else arcs[~i][::-1] for i in r]) for r in poly] for q in d['objects']['countries']['geometries'] if q.get('id') == iso_num for poly in _polys(q)]


def path(polys):
    p = skia.Path(); p.setFillType(skia.PathFillType.kEvenOdd)
    for poly in polys:
        for r in poly:
            x, y = P(r[:, 1], r[:, 0])
            if x.max() < -300 or x.min() > W + 300 or y.max() < -300 or y.min() > H + 300: continue
            p.addPoly([skia.Point(float(a), float(b)) for a, b in zip(x, y)], True)
    return p


def mask(fn):
    s = skia.Surface.MakeRasterN32Premul(W, H); c = s.getCanvas(); c.clear(skia.ColorBLACK); fn(c); return s.toarray(colorType=skia.kRGBA_8888_ColorType)[..., 0].astype(np.float32) / 255


def land():
    white = lambda **k: skia.Paint(AntiAlias=True, Color=skia.ColorWHITE, **k); st = lambda w: white(Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)
    pt, others = path(rings('620')), path(rings('724') + rings('504') + rings('012')); al = path(rings('620') + rings('724') + rings('504') + rings('012'))
    mp, mo = mask(lambda c: c.drawPath(pt, white())), mask(lambda c: c.drawPath(others, white())); ld = np.clip(mp + mo, 0, 1)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); lat = LAT0 - (yy - CY) / K; lon = LON0 + (xx - CX) / K / np.cos(np.radians(lat))
    T = np.asarray(Image.open(os.path.join(EARTH, 'earth-topology.png')).convert('L'), np.float32) / 255; h, w = T.shape
    e = ndi.map_coordinates(T, [(90 - lat) / 180 * h - .5, (lon + 180) / 360 * w - .5], order=3, mode='nearest')
    rg = np.random.default_rng(4); n = 0
    for sg, a in ((70, 1.), (32, .62), (15, .36), (7, .17)):                       # ridged grain, stronger where the ground is high
        q = ndi.gaussian_filter(rg.standard_normal((H // 2, W // 2)).astype(np.float32), sg / 2); q /= q.std(); n = n + a * (1 - np.abs(q)) * sg
    n = ndi.zoom(n, 2, order=1)[:H, :W]; hi = ndi.gaussian_filter(e, 30); hi = np.clip((hi - hi[ld > .5].min()) / np.ptp(hi[ld > .5]), 0, 1)
    z = ndi.gaussian_filter(e, 5) * 950 + n * (.12 + .75 * hi); gy, gx = np.gradient(z); shade = np.tanh((gx * -.70 + gy * -.72) * -.55) * -1
    R = skia.Surface.MakeRasterN32Premul(W, H)
    def rv(c, halo=0.):
        for w0, t in RIVERS:
            q = np.array([[float(v) for v in a.split(',')] for a in t.split()]); from scipy.interpolate import CubicSpline
            u = np.linspace(0, len(q) - 1, len(q) * 26); f = CubicSpline(np.arange(len(q)), q)(u); rr = np.random.default_rng(int(w0 * 7 + len(q)))
            wob = ndi.gaussian_filter1d(rr.standard_normal((len(u), 2)), 3, axis=0) * .055; wob[:3] = 0; f = f + wob; x, y = P(f[:, 0], f[:, 1])
            for i in range(len(u) - 1): c.drawLine(float(x[i]), float(y[i]), float(x[i + 1]), float(y[i + 1]), st(max(3.2, w0 * (1 - .75 * i / len(u))) + halo))
    riv = mask(rv) * ld; hx = lambda c: np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], np.float32) / 255
    sun = hx('#FFC53D') + (hx('#FFDB7C') - hx('#FFC53D')) * np.clip(.25 + hi * .8, 0, 1)[..., None]; neu = hx('#A9A797') + (hx('#C6C2B3') - hx('#A9A797')) * np.clip(hi * 1.1, 0, 1)[..., None]
    lc = np.where((mp > mo)[..., None], sun, neu); lc = np.clip(lc * (1 + .17 * shade[..., None]), 0, 1)
    d = ndi.distance_transform_edt(ld < .5); low = ndi.gaussian_filter(d, 10); q = ndi.gaussian_filter(rg.standard_normal((H // 4, W // 4)).astype(np.float32), 34); q = np.pad(ndi.zoom(q / q.std(), 4, order=1), 4, "edge")[:H, :W]; low = np.clip(low + q * 34 * np.clip(low / 90, 0, 1), 0, None)
    sea = hx('#155BB4') + (hx('#0E86DA') - hx('#155BB4')) * np.exp(-(low / 190) ** 1.5)[..., None]; sea = sea + (hx('#46B4F2') - sea) * (.75 * np.exp(-low / 26))[..., None]
    lc = lc + (hx('#2C98E4') - lc) * riv[..., None]; px = sea * (1 - ld[..., None]) + lc * ld[..., None]
    s = Screen(); s.blit(np.clip(px * 255 + .5, 0, 255).astype(np.uint8), 0, 0); c = s.c; c.save(); c.scale(1 / 3, 1 / 3)
    L = lambda col, a, w, **k: skia.Paint(AntiAlias=True, Color=skia.ColorSetA(col, int(a * 255)), Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeJoin=skia.Paint.kRound_Join, **k)
    c.drawPath(al, L(skia.ColorWHITE, .55, 2.4)); c.drawPath(pt, L(0xFF6A4300, .30, 11, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 5))); c.drawPath(pt, L(skia.ColorWHITE, 1, 5)); c.restore(); s.changed(); return s



