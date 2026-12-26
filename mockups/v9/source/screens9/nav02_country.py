"""Navigation screen 02, the country level: Portugal in the afternoon sun, the path back to the world, the sheet of its cities.
cd /home/user/v2 && python3 screens/nav02_country.py [out.png]"""
import sys; sys.path.insert(0, '/home/user/v2')
import json
import numpy as np, skia
from scipy import ndimage as ndi
from kit import *
from kit import nav
from scenes.globe3 import Globe
from scenes.world_data import cities
from screens.s02_world_blue import LOOK, WHEN, SOFT, calm_sunrise

CAMERA = dict(radius=3700, lat0=24, lon0=-24, roll_deg=13)      # seen from over the Atlantic, as on the World screen
LISBON_AT = (250, 326)                                          # where Lisbon sits on the screen, pt; the camera is slid to it
VIEW = dict(LOOK, relief=.23, texture=.50)            # the height map is coarser than this view: held low, so no blotches
P2, P1 = '/home/user/v2/assets/photos2/', '/home/user/v2/v1src/assets/photos/'
#        name, places, picture (stand-in), focus
ROWS = [('Lisbon', 38, P2 + 'viewpoint-dusk.png', (.5, .47)), ('Porto', 7, P2 + 'lisbon-street-2019.png', (.5, .55)),
        ('Sintra', 3, P1 + 'lisbon-castle-view.png', (.5, .3)), ('Cascais', 2, P1 + 'lisbon-tiles.png', (.2, .5)),
        ('Évora', 2, P1 + 'lisbon-river-arch.png', (.5, .4))]
TOP, ROW_H = 498, 57


def places():
    """Portugal's five cities at full strength, everything else held back. Cascais is not in world_data, so it is added here."""
    names = {r[0] for r in ROWS}; out = []
    for c in cities():
        if c['country'] == 'PRT':
            if c['name'] in names: out.append(dict(c, weight=0))          # drawn below, crisply, over the outline
        else: out.append(dict(c, weight=.30))
    here = {c['name']: (c['lat'], c['lon']) for c in cities() if c['name'] in names}; here['Cascais'] = (38.70, -9.42)
    return out, here


def portugal():
    """Mainland outline, [(lon, lat)], from world-atlas (Natural Earth, public domain) 1:10m."""
    t = json.load(open('/home/user/v2/node_modules/world-atlas/countries-10m.json')); sc, tr = t['transform']['scale'], t['transform']['translate']
    g = next(o for o in t['objects']['countries']['geometries'] if o['properties']['name'] == 'Portugal')
    def ring(ids):
        out = []
        for i in ids:
            a = np.cumsum(np.array(t['arcs'][i if i >= 0 else ~i]), 0) * sc + tr; a = a if i >= 0 else a[::-1]; out += list(a[1 if out else 0:])
        return np.array(out)
    return max((ring(p[0]) for p in g['arcs']), key=len)


def crisp(px, land):
    """The source map is 4096 px round, stretched about six times here. Local contrast is brought back on land, plus a very
    fine ground grain (+-5%), so it does not go soft. The grain is invented texture, not data."""
    a = px.astype(np.float32) / 255; y = a @ np.array([.2126, .7152, .0722], np.float32); L = np.log(y + .04)
    d = .75 * (ndi.gaussian_filter(L, 1.2) - ndi.gaussian_filter(L, 7)) + .35 * (ndi.gaussian_filter(L, 5) - ndi.gaussian_filter(L, 22))
    rng = np.random.default_rng(5); n = sum(w * (lambda q: q / q.std())(ndi.gaussian_filter(rng.standard_normal(y.shape, np.float32), sg)) for sg, w in ((1.1, .4), (2.4, .6), (5, .5)))
    k = np.exp((np.clip(d, -.35, .35) + .042 * n) * land)[..., None]; return np.clip(a * k, 0, 1)


def main(out='/mnt/project-files/mockups/v2/navigation/nav-02-country.png', camera=CAMERA, view=VIEW):
    s = Screen(); others, here = places(); g = Globe(1206, 2622, cx=0, cy=0, **camera, when=WHEN)
    q = g.project(*here['Lisbon']); g = Globe(1206, 2622, cx=LISBON_AT[0] * 3 - q[0], cy=LISBON_AT[1] * 3 - q[1], **camera, when=WHEN)
    px = calm_sunrise(g.render(others, (), **view))
    pt = lambda la, lo: tuple(v / 3 for v in g.project(la, lo)[:2])

    # the country: its own light kept and lifted a little, its neighbours a step down, one hairline between them
    ring = portugal(); path = skia.Path(); path.addPoly([skia.Point(*pt(la, lo)) for lo, la in ring], True)
    m = skia.Surface(1206, 2622); m.getCanvas().scale(3, 3); m.getCanvas().drawPath(path, skia.Paint(AntiAlias=True, Color=0xFFFFFFFF))
    k = m.toarray()[..., 3:4].astype(np.float32) / 255; G = g._ground(); x0, y0, x1, y1 = G['box']; land = np.zeros(px.shape[:2], np.float32); land[y0:y1, x0:x1] = G['land']
    a = crisp(px, land); lum = (a @ np.array([.2126, .7152, .0722], np.float32))[..., None]
    lit = np.clip((lum + (a - lum) * 1.12) * 1.34, 0, 1); a = a * (1 - .14 * land[..., None]) * (1 - k) + lit * k
    s.blit((a * 255 + .5).astype(np.uint8), 0, 0)
    s.c.drawPath(path, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=.8, StrokeJoin=skia.Paint.kRound_Join, Color4f=skia.Color4f(1, 1, 1, .85))); s.changed()

    # its cities: fine points; Lisbon, selected in the sheet, is the large one
    for n, (la, lo) in sorted(here.items(), key=lambda q: q[0] == 'Lisbon'):
        x, y = pt(la, lo); r = {'Lisbon': 3.3, 'Sintra': 1.4, 'Cascais': 1.4}.get(n, 2.3)
        s.c.drawCircle(x, y, r + .6, paint(T.rgba(T.BLACK, .6))); s.c.drawCircle(x, y, r, paint(T.WHITE)); print(n, round(x), round(y))
    s.changed(); labels = []
    for n, size, wt, col, dx in (('Lisbon', 17, 'semibold', T.WHITE, 14), ('Porto', 15, 'medium', SOFT, 9)):
        x, y = pt(*here[n]); w = measure(n, size=size, weight=wt); labels.append((n, round(contrast_ratio(s, x - dx - w, y - 7, w, 14, col), 1)))
        text(s, n, x - dx, y + size * .36, size=size, weight=wt, color=col, align='right')
    print('map labels', labels, 'clock', round(contrast_ratio(s, 40, 22, 60, 18), 1), 'battery', round(contrast_ratio(s, 290, 24, 80, 14), 1))

    nav.path_capsule(s, ['World', 'Portugal']); nav.years_capsule(s)

    # the Sahara lies under the right half of the sheet: cooled towards the sea before the glass blurs it, so the sheet stays one dark blue piece
    f = s.snapshot()[..., :3].astype(np.float32); m = skia.Surface(1206, 2622); m.getCanvas().scale(3, 3)
    m.getCanvas().drawPath(rrect(20, TOP + 12, T.W - 40, T.H - 20 - TOP - 12, 30), skia.Paint(AntiAlias=True, Color=0xFFFFFFFF, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 6)))
    v = m.toarray()[..., 3:4].astype(np.float32) / 255 * land[..., None] * .62
    s.blit((f * (1 - v) + np.array([34, 78, 140], np.float32) * v + .5).astype(np.uint8), 0, 0)
    x, y, w, h = nav.glass_sheet(s, TOP, 'Portugal', 'Five cities, last there in December 2025')
    y = nav.sheet_section(s, x, y + 16, 'Cities'); print('rows start', y)
    bare = s.snapshot().copy(); rr = skia.RRect(); rr.setRectRadii(skia.Rect.MakeLTRB(8.5, TOP, T.W - 8.5, T.H - 8.5), [skia.Point(36, 36)] * 2 + [skia.Point(53.5, 53.5)] * 2)
    s.c.save(); s.c.clipRRect(rr, True)
    for i, (n, count, pic, f) in enumerate(ROWS):
        y = nav.sheet_row(s, x, y, w, n, f'{count} places', pic, selected=i == 0, h=ROW_H, separator=i < 4, chevron=i < 4, focus=f)
    s.c.restore(); full = s.snapshot().copy()                                  # the list runs on under the edge: it fades out, as a scrolled list does
    v = np.clip((np.arange(2622) / 3 - 855) / 9, 0, 1); v = (v * v * (3 - 2 * v))[:, None, None]
    s.blit((full[..., :3] * (1 - v) + bare[..., :3] * v + .5).astype(np.uint8), 0, 0); nav.report()
    status_bar(s); home_indicator(s)
    print(s.save(out))


if __name__ == '__main__':
    main(*sys.argv[1:])
