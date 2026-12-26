"""Round 4, Map tab just after a tap on Mexico: the country lifts, its places come up in a sheet.  python3 /home/user/v2/screens9/r4_03_tap_country.py [out.png]"""
import sys; sys.path.insert(0, '/home/user/v2')
import numpy as np, skia
from scipy import ndimage as ndi
from kit import *
from kit import nav
from scenes import globe4b as g4b
from scenes.globe4b import Globe, STATES, _rings
from scenes.globe2 import vec
from scenes.world_data import cities, COUNTRIES
from screens.r3_01_map import NAMES, counts, marker

OUT = '/home/user/v2/out/v9/v3/round4/03-tap-country.png'
R = 1440
CAMERA = dict(cx=610, cy=418 + R, radius=R, lat0=-6, lon0=-104, roll_deg=16)     # same top edge as the base, turned south and a little closer
DIM = .82; SCALE = 1.045; RISE = 3.0; DROP = 5.5                               # rest of the globe; Mexico's growth; pt up; pt of shadow offset
SHEET = 544
ROWS = ('Mexico City', 'Oaxaca', 'Sayulita')
CORAL = skia.Color4f(1, .416, .353, 1).toColor()


class Lit(Globe):
    shade = dict(g4b.SHADE, MEX='#FF3A34')


def main(out=OUT):
    isos = [k for k, *_ in COUNTRIES]; g = Lit(1206, 2622, **CAMERA); s = Screen()
    rest = g.render([k for k in isos if k != 'MEX'], STATES); lit = g.render(isos, STATES)
    mex = [c for c in cities() if c['country'] == 'MEX']; P = []
    s.blit(rest, 0, 0)
    for c in cities():
        if c['name'] in NAMES and c['country'] != 'MEX':
            x, y, vis, z = g.project(c['lat'], c['lon'])
            if vis and z > .06: P.append((y / 3, x / 3))
    for y, x in sorted(P): marker(s, x, y)
    s.changed()

    # Mexico: its shape on screen (specks of islands left out), grown a little about its middle and raised
    big = [p for p in _rings('MEX') if np.ptp(vec(p[0][:, 1], p[0][:, 0]) @ g.r) * g.R > 24]
    path = g._path(big); x0, y0 = g._ground()['box'][:2]; path.offset(float(x0), float(y0)); b = path.getBounds()
    mx, my = b.centerX(), b.centerY(); up = lambda x, y: (mx + (x - mx) * SCALE, my + (y - my) * SCALE - RISE * 3)
    M = skia.Matrix(); M.setScale(SCALE, SCALE, mx, my); M.postTranslate(0, -RISE * 3); path.transform(M)

    def cover(p, width=None):
        a = np.zeros((2622, 1206), np.uint8); f = skia.Surface.MakeRasterDirect(skia.ImageInfo.MakeA8(1206, 2622), a, 1206); q = skia.Paint(AntiAlias=True)
        if width: q.setStyle(skia.Paint.kStroke_Style); q.setStrokeWidth(width); q.setStrokeJoin(skia.Paint.kRound_Join)
        f.getCanvas().drawPath(p, q); f.flushAndSubmit(); del f; return a.astype(np.float32) / 255
    m = cover(path); line = cover(path, 1.8 * 3); solid = np.maximum(m, line)
    a = s.snapshot(); img = a[..., :3].astype(np.float32) * DIM
    far = ndi.shift(ndi.gaussian_filter(solid, 13), ((DROP + 1.5) * 3, 3), order=1); near = ndi.shift(ndi.gaussian_filter(solid, 4.5), (DROP * 3, 2), order=1)
    img *= ((1 - .50 * far) * (1 - .52 * near))[..., None]
    yy, xx = np.mgrid[0:2622, 0:1206].astype(np.float32); sy, sx = my + (yy + RISE * 3 - my) / SCALE, mx + (xx - mx) / SCALE
    top = np.dstack([ndi.map_coordinates(lit[..., k].astype(np.float32), [sy, sx], order=1) for k in range(3)])
    lum = top.mean(-1, keepdims=True); top = np.clip(lum + (top - lum) * 1.06, 0, 255) * 1.04
    img = img * (1 - m[..., None]) + top * m[..., None]; img = img * (1 - line[..., None]) + 255 * line[..., None]
    s.blit(np.clip(img + .5, 0, 255).astype(np.uint8), 0, 0)
    Q = []
    for c in mex:
        x, y, vis, z = g.project(c['lat'], c['lon']); x, y = up(x, y); Q.append((y / 3, x / 3, c['name']))
    for y, x, _ in sorted(Q): marker(s, x, y)
    s.changed(); print(len(mex), [(n, round(x), round(y)) for y, x, n in sorted(Q)])

    counts(s)
    x, y, w, h = nav.glass_sheet(s, SHEET, 'Mexico', title_size=30)
    y += 11; s.c.drawCircle(x + 5, y - 5, 5, paint(CORAL)); text(s, f'{len(mex)} cities', x + 17, y, size=15, color=nav.SECOND); y += 10
    by = {c['name']: c for c in mex}
    for n in ROWS: y = nav.sheet_row(s, x, y, w, n, detail=str(max(by[n]['years'])), chevron=False, h=49)
    nav.sheet_row(s, x, y, w, 'See all in Places', h=49, separator=False); print('rows end', y + 49); nav.report()
    status_bar(s); home_indicator(s); print(s.save(out)); return s


if __name__ == '__main__':
    main(*sys.argv[1:])
