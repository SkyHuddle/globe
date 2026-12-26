"""Map tab 2: Mexico tapped. It rises, a little larger and brighter, on a real shadow; its neighbours keep their colour and step back only slightly."""
from q_map_tab_common import *
from y_map_tab_2 import heal
import q_places_common as QP
from q_globe import *
from q_map_tab_common import *
from b_common import _rings, _vec
CAM = dict(cx=590, cy=414 + 2050, radius=2050, lat0=-9.5, lon0=-99.5, roll_deg=0)


# all ten cities have their marker, as large as the ones beside the country. Five of them step aside by up to 3 points, so that two heads never touch: (x, y) in points
ASIDE = {'Guanajuato': (-1.6, 0), 'Querétaro': (1.6, .6), 'Mexico City': (-1.2, 0), 'Puebla': (1.6, .4), 'Mérida': (-.8, 0), 'Valladolid': (-3.6, 1.2), 'Tulum': (.4, 0)}


def card(s, country, facts, y, h, quiet, lead):
    """A country's card on the Map: the water of a map tile, and the very head of the opened country in Places (q_places_common.bar_words). The quiet button left, the white one right."""
    c = s.c; X, W = MARGIN, CONTENT_W
    c.drawPath(rrect(X, y + 7, W, h, RADIUS.card), paint(T.BLACK, .42, blur=13)); c.drawPath(rrect(X, y + 1.5, W, h, RADIUS.card), paint(T.BLACK, .34, blur=3))
    QP.sea_card(s, y, h); p = rrect(X, y, W, h, RADIUS.card); c.save(); c.clipPath(p, True); c.drawPath(p, paint(WHITE, .22, stroke=1.4)); c.restore(); s.changed()
    QP.bar_words(s, country, y, facts)
    round_button(s, 'x', X + W - 12 - 22, y + 12 + 22)
    by = y + h - 16 - 50; wq = wide(quiet, 'body', True) + 40; quiet_button(s, quiet, INSET, by, wq); primary_button(s, lead, INSET + wq + 8, by, W - 32 - 8 - wq)


def lifted(cam, iso, seats, scale=1.055, rise=4.0, drop=8.0, calm=.32):
    s = Screen(); g, a = picture(cam, [k for k in VISITED if k != iso]); _, lit = picture(cam); a, lit = seen(a), seen(lit); s.globe = g
    old = country_mask(g, iso, 0); hole = ndi.binary_dilation(old > .02, iterations=9); a = q_globe.stepped(heal(a, hole), calm)
    s.blit(np.clip(a + .5, 0, 255).astype(np.uint8), 0, 0); s.changed(); seated(seats)(s, 'pins', skip=iso)
    big = [p for p in _rings(iso) if np.ptp(_vec(p[0][:, 1], p[0][:, 0]) @ g.r) * g.R > 24]
    path = g._path(big); x0, y0 = g._ground()['box'][:2]; path.offset(float(x0), float(y0)); b = path.getBounds(); mx, my = b.centerX(), b.centerY()
    M = skia.Matrix(); M.setScale(scale, scale, mx, my); M.postTranslate(0, -rise * 3); path.transform(M)

    def cover(width=None):
        q = np.zeros((2622, 1206), np.uint8); f = skia.Surface.MakeRasterDirect(skia.ImageInfo.MakeA8(1206, 2622), q, 1206); p = skia.Paint(AntiAlias=True)
        if width: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(width); p.setStrokeJoin(skia.Paint.kRound_Join)
        f.getCanvas().drawPath(path, p); f.flushAndSubmit(); del f; return q.astype(np.float32) / 255
    m, line = cover(), cover(6.6); solid = np.maximum(m, line); img = s.snapshot()[..., :3].astype(np.float32)
    if iso == 'MEX':                                         # the head of the Gulf of California: where Mexico has moved away there is water under its border, not a leftover of Arizona's coral
        (u, v), (w, z) = ([float(q) for q in g.project(*p)[:2]] for p in ((31.3, -114.6), (30.0, -113.9))); yy, xx = np.mgrid[0:2622, 0:1206]
        d = np.clip((66 - np.hypot(xx - u, yy - v)) / 6, 0, 1) * (np.maximum.accumulate(solid, 0) > .5); img = img + (img[int(z), int(w)] - img) * d[..., None]
    # three shadows that lean away from the lamp, down and to the right: contact, body, reach
    for sig, dx, dy, k in ((4, 3, 7, .40), (12, 11, 20, .42), (34, 20, 42, .34)): img *= (1 - k * ndi.shift(ndi.gaussian_filter(solid, sig), (dy, dx), order=1))[..., None]
    core = ndi.binary_erosion(old > .98, iterations=5); i = ndi.distance_transform_edt(~core, return_distances=False, return_indices=True); lit = lit[tuple(i)]
    yy, xx = np.mgrid[0:2622, 0:1206].astype(np.float32); sy, sx = my + (yy + rise * 3 - my) / scale, mx + (xx - mx) / scale
    top = np.dstack([ndi.map_coordinates(lit[..., k], [sy, sx], order=1) for k in range(3)])
    edge = np.clip(ndi.gaussian_filter(m, 9) - ndi.shift(ndi.gaussian_filter(m, 9), (7, 7), order=1), 0, 1)[..., None]      # the raised edge catches the lamp at the upper left
    top = top * 1.07 + (255 - top) * (.05 + .42 * edge); top = np.clip(top, 0, 255)
    img = img * (1 - m[..., None]) + top * m[..., None]; img = img * (1 - line[..., None]) + 255 * line[..., None]
    s.blit(np.clip(img + .5, 0, 255).astype(np.uint8), 0, 0); Q = []
    for c in cities():
        if c['country'] == iso:
            x, y, vis, z = g.project(c['lat'], c['lon'])
            dx, dy = ASIDE.get(c['name'], (0, 0))
            if vis: Q.append(((my + (y - my) * scale - rise * 3) / 3 + dy, (mx + (x - mx) * scale) / 3 + dx))
    assert len(Q) == count(iso); print('   markers', len(Q), 'nearest two', round(min(np.hypot(a[0] - b[0], a[1] - b[1]) for a in Q for b in Q if a is not b), 1))
    for y, x in sorted(Q): marker(s, x, y, 18)
    s.changed(); return s


if __name__ == '__main__':
    names = fair(CAM, skip=('MEX',), extra=('Cleveland', 'San José'), gap=30, leave=('Tucson', 'Marfa')); s = one_glass(lifted(CAM, 'MEX', names)); counts_row(s); wheel_button(s); near_chrome(s, names); assert count('MEX') == 10
    H = 160; card(s, 'mexico', MT.facts_line('mexico'), FLOAT_BOTTOM - H, H, 'Add a city', 'Open in Places'); chrome(s, 0); save(s, OUT + '02-country.png')
