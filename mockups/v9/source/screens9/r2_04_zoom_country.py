"""Round 2: the Map zoomed to Portugal, the globe's curve nearly gone.  python3 screens/r2_04_zoom_country.py [out.png]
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


def ground():
    white = lambda **k: skia.Paint(AntiAlias=True, Color=skia.ColorWHITE, **k); st = lambda w: white(Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)
    pt, others = path(rings('620')), path(rings('724') + rings('504') + rings('012')); al = path(rings('620') + rings('724') + rings('504') + rings('012'))
    mp, mo = mask(lambda c: c.drawPath(pt, white())), mask(lambda c: c.drawPath(others, white())); land = np.clip(mp + mo, 0, 1)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); lat = LAT0 - (yy - CY) / K; lon = LON0 + (xx - CX) / K / np.cos(np.radians(lat))
    T = np.asarray(Image.open(os.path.join(EARTH, 'earth-topology.png')).convert('L'), np.float32) / 255; h, w = T.shape
    e = ndi.map_coordinates(T, [(90 - lat) / 180 * h - .5, (lon + 180) / 360 * w - .5], order=3, mode='nearest')
    rg = np.random.default_rng(4); n = 0
    for sg, a in ((70, 1.), (32, .62), (15, .36), (7, .17)):                       # ridged grain, stronger where the ground is high
        q = ndi.gaussian_filter(rg.standard_normal((H // 2, W // 2)).astype(np.float32), sg / 2); q /= q.std(); n = n + a * (1 - np.abs(q)) * sg
    n = ndi.zoom(n, 2, order=1)[:H, :W]; hi = ndi.gaussian_filter(e, 30); hi = np.clip((hi - hi[land > .5].min()) / np.ptp(hi[land > .5]), 0, 1)
    z = ndi.gaussian_filter(e, 5) * 950 + n * (.12 + .75 * hi); gy, gx = np.gradient(z); shade = np.tanh((gx * -.70 + gy * -.72) * -.55) * -1
    R = skia.Surface.MakeRasterN32Premul(W, H)
    def rv(c, halo=0.):
        for w0, t in RIVERS:
            q = np.array([[float(v) for v in a.split(',')] for a in t.split()]); from scipy.interpolate import CubicSpline
            u = np.linspace(0, len(q) - 1, len(q) * 26); f = CubicSpline(np.arange(len(q)), q)(u); rr = np.random.default_rng(int(w0 * 7 + len(q)))
            wob = ndi.gaussian_filter1d(rr.standard_normal((len(u), 2)), 3, axis=0) * .055; wob[:3] = 0; f = f + wob; x, y = P(f[:, 0], f[:, 1])
            for i in range(len(u) - 1): c.drawLine(float(x[i]), float(y[i]), float(x[i + 1]), float(y[i + 1]), st(max(3.2, w0 * (1 - .75 * i / len(u))) + halo))
    riv = mask(rv) * land; hx = lambda c: np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], np.float32) / 255
    sun = hx('#FFD467') + (hx('#FFEBB0') - hx('#FFD467')) * np.clip(.25 + hi * .8, 0, 1)[..., None]; neu = hx('#C9C6AE') + (hx('#E4DDCB') - hx('#C9C6AE')) * np.clip(hi * 1.1, 0, 1)[..., None]
    lc = np.where((mp > mo)[..., None], sun, neu); lc = np.clip(lc * (1 + .17 * shade[..., None]), 0, 1)
    d = ndi.distance_transform_edt(land < .5); low = ndi.gaussian_filter(d, 10); q = ndi.gaussian_filter(rg.standard_normal((H // 4, W // 4)).astype(np.float32), 34); q = np.pad(ndi.zoom(q / q.std(), 4, order=1), 4, "edge")[:H, :W]; low = np.clip(low + q * 34 * np.clip(low / 90, 0, 1), 0, None)
    sea = hx('#155BB4') + (hx('#0E86DA') - hx('#155BB4')) * np.exp(-(low / 190) ** 1.5)[..., None]; sea = sea + (hx('#46B4F2') - sea) * (.75 * np.exp(-low / 26))[..., None]
    lc = lc + (hx('#2C98E4') - lc) * riv[..., None]; px = sea * (1 - land[..., None]) + lc * land[..., None]
    s = Screen(); s.blit(np.clip(px * 255 + .5, 0, 255).astype(np.uint8), 0, 0); c = s.c; c.save(); c.scale(1 / 3, 1 / 3)
    L = lambda col, a, w, **k: skia.Paint(AntiAlias=True, Color=skia.ColorSetA(col, int(a * 255)), Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeJoin=skia.Paint.kRound_Join, **k)
    c.drawPath(al, L(skia.ColorWHITE, .55, 2.4)); c.drawPath(pt, L(0xFF6A4300, .30, 11, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 5))); c.drawPath(pt, L(skia.ColorWHITE, 1, 5)); c.restore(); s.changed(); return s


def fades(s, top=150, bottom=140):
    c = s.c; g = lambda y0, y1, a, b: skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y1)], [skia.ColorSetARGB(int(a * 255), 4, 16, 34), skia.ColorSetARGB(int(b * 255), 4, 16, 34)]))
    c.drawRect(skia.Rect.MakeXYWH(0, 0, 402, top), g(0, top, .62, 0)); c.drawRect(skia.Rect.MakeXYWH(0, 874 - bottom, 402, bottom), g(874 - bottom, 874, 0, .42)); s.changed()


def pin_big(s, x, y, r=7.5, fill=0xFFFFFFFF, dot=None):
    """a real pin: round head on a short point, tip at x, y"""
    c = s.c; hy = y - r * 2.05; p = skia.Path(); p.addCircle(x, hy, r); q = skia.Path(); q.moveTo(x - r * .74, hy + r * .67); q.quadTo(x - r * .2, y - r * .5, x, y); q.quadTo(x + r * .2, y - r * .5, x + r * .74, hy + r * .67); q.close(); p = skia.Op(p, q, skia.kUnion_PathOp)
    c.drawOval(skia.Rect.MakeXYWH(x - r * .8, y - r * .3, r * 1.6, r * .7), paint(T.BLACK, .45, blur=1.6))
    c.drawPath(p, paint(0xFF15120B, stroke=3.2)); c.drawPath(p, paint(fill)); c.drawCircle(x, hy, r * .40, paint(0xFF15120B if dot is None else dot))


def halo_text(s, t, x, y, size, align='left', weight='semibold', **k):
    from kit.text import measure
    w = measure(t, size=size, weight=weight, **k); x0 = {'left': x, 'center': x - w / 2, 'right': x - w}[align]
    for a, r in ((.62, 3.2), (.75, 1.3)):                                # a soft dark plate the shape of the words
        l = skia.Paint(ImageFilter=skia.ImageFilters.DropShadowOnly(0, .4, r, r, skia.ColorSetARGB(int(a * 255), 10, 14, 22)))
        for _ in range(2): s.c.saveLayer(None, l); text(s, t, x0, y, size=size, weight=weight, color=T.WHITE, **k); s.c.restore()
    text(s, t, x0, y, size=size, weight=weight, color=T.WHITE, **k)


def place_capsule(s, title, sub, x=16, y=62):
    from kit.text import measure
    w = 44 + max(measure(title, size=20, width='semiexpanded', weight='bold'), measure(sub, size=13, weight='medium')) + 20; nav.dark_glass(s, x, y, w, 56, tint=.50)
    icon(s, 'caret-left', x + 24, y + 28, 19, T.WHITE, weight='bold'); text(s, title, x + 42, y + 26, size=20, width='semiexpanded', weight='bold'); text(s, sub, x + 42, y + 43.5, size=13, weight='medium', color=T.rgba(T.WHITE, .82))


LABEL = {'Lisbon': (15, -10, 'left', 19), 'Sintra': (-2, -31, 'center', 15), 'Porto': (12, -10, 'left', 17), 'Coimbra': (12, -10, 'left', 15), 'Évora': (12, -10, 'left', 15), 'Lagos': (12, -10, 'left', 15), 'Seville': (-12, -10, 'right', 14)}

if __name__ == '__main__':
    s = ground(); fades(s)
    text(s, 'S P A I N', 338, 400, size=15, weight='semibold', color=T.rgba(0xFF3B3A30, .55), align='center')
    cs = sorted([c for c in cities() if c['name'] in LABEL], key=lambda c: -c['lat']); print(len([c for c in cs if c['country'] in ('PRT', 'Portugal')]), cs[0])
    for c in cs: x, y = P(c['lat'], c['lon']); c['xy'] = (float(x) / 3, float(y) / 3); pin_big(s, *c['xy'], r=8.4 if c['name'] == 'Lisbon' else 6.2 if c['name'] == 'Seville' else 7.2)
    for c in cs: dx, dy, a, z = LABEL[c['name']]; halo_text(s, c['name'], c['xy'][0] + dx, c['xy'][1] + dy, z, a)
    s.changed(); place_capsule(s, 'Portugal', '6 cities'); nav3.tab_bar3(s, 0); add_button4(s); nav3.report(); status_bar(s); home_indicator(s); print(s.save(sys.argv[1] if len(sys.argv) > 1 else OUT))
