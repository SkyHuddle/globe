"""Map tab 2: Mexico tapped. One design: the raised country, clean all round, and the dark blue card with the head of an opened country in Places."""
from y_map_tab_common import *
from b_common import _render, _rings, _vec
CAM = dict(cx=603, cy=414 + 2050, radius=2050, lat0=-9.5, lon0=-99, roll_deg=-2)
CROWDED = {'Valladolid'}                                                # its pin would lie on Tulum's; the home globe shows Tulum
NIGHT, SEA, OCEAN = 0xFF091A36, 0xFF0A2247, 0xFF10407F                    # the map tiles' own water


def heal(img, hole):
    """Paint over a country's old place with what lies next to it, sea beside sea and land beside land, so nothing of it shows from under the raised one."""
    i = ndi.distance_transform_edt(hole, return_distances=False, return_indices=True); f = img[tuple(i)]
    soft = np.dstack([ndi.gaussian_filter(f[..., k], 7) for k in range(3)]); a = np.clip(ndi.gaussian_filter(hole.astype(np.float32), 1.5) * 1.6, 0, 1)[..., None]
    return img * (1 - a) + soft * a


def lifted(cam, iso, seats, scale=1.045, rise=3.0, drop=5.5, night=.76):
    """The tapped country in full colour, raised; every other visited country keeps its continent's hue in shade (darker, not greyer)."""
    g = Globe(1206, 2622, **cam); g._cam = dict(cam); s = Screen(); s.globe = g; isos = [k for k, *_ in COUNTRIES]
    a = _render(g, [k for k in isos if k != iso])[..., :3].astype(np.float32); lit = _render(g, isos)[..., :3].astype(np.float32)
    old = country_mask(g, iso, 0); hole = ndi.binary_dilation(old > .02, iterations=9)
    rest = np.clip((a[..., 0] - a[..., 1] - 25) / 45, 0, 1)
    a = heal(a, hole); a *= .84; warm = np.clip(ndi.gaussian_filter(rest, 1) * (1 - hole), 0, 1)[..., None]; a *= 1 - (1 - night) * warm
    s.blit(np.clip(a, 0, 255).astype(np.uint8), 0, 0); s.changed(); seated(seats)(s, 'pins', skip=iso)
    big = [p for p in _rings(iso) if np.ptp(_vec(p[0][:, 1], p[0][:, 0]) @ g.r) * g.R > 24]
    path = g._path(big); x0, y0 = g._ground()['box'][:2]; path.offset(float(x0), float(y0)); b = path.getBounds(); mx, my = b.centerX(), b.centerY()
    M = skia.Matrix(); M.setScale(scale, scale, mx, my); M.postTranslate(0, -rise * 3); path.transform(M)

    def cover(width=None):
        q = np.zeros((2622, 1206), np.uint8); f = skia.Surface.MakeRasterDirect(skia.ImageInfo.MakeA8(1206, 2622), q, 1206); p = skia.Paint(AntiAlias=True)
        if width: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(width); p.setStrokeJoin(skia.Paint.kRound_Join)
        f.getCanvas().drawPath(path, p); f.flushAndSubmit(); del f; return q.astype(np.float32) / 255
    m, line = cover(), cover(5.4); solid = np.maximum(m, line); img = s.snapshot()[..., :3].astype(np.float32)
    far = ndi.shift(ndi.gaussian_filter(solid, 13), ((drop + 1.5) * 3, 3), order=1); near = ndi.shift(ndi.gaussian_filter(solid, 5), (drop * 3 - 4, 2), order=1)
    img *= ((1 - .46 * far) * (1 - .44 * near))[..., None]
    # the country's own ground, colour carried past its edge first so the old white coastline and sea never show inside the new one
    core = ndi.binary_erosion(old > .98, iterations=5); i = ndi.distance_transform_edt(~core, return_distances=False, return_indices=True); lit = lit[tuple(i)]
    yy, xx = np.mgrid[0:2622, 0:1206].astype(np.float32); sy, sx = my + (yy + rise * 3 - my) / scale, mx + (xx - mx) / scale
    top = np.dstack([ndi.map_coordinates(lit[..., k], [sy, sx], order=1) for k in range(3)]); lum = top.mean(-1, keepdims=True); top = np.clip((lum + (top - lum) * 1.06) * 1.04, 0, 255)
    img = img * (1 - m[..., None]) + top * m[..., None]; img = img * (1 - line[..., None]) + 255 * line[..., None]
    s.blit(np.clip(img + .5, 0, 255).astype(np.uint8), 0, 0); Q = []
    for c in cities():
        if c['country'] == iso and c['name'] not in CROWDED:
            x, y, vis, z = g.project(c['lat'], c['lon'])
            if vis: Q.append(((my + (y - my) * scale - rise * 3) / 3, (mx + (x - mx) * scale) / 3))
    for y, x in sorted(Q): marker(s, x, y)
    s.changed(); space(s); return s


def card(s, country, facts, y, h, *actions):
    """A country's card on the Map: the water of a map tile, and the same head as the opened country in Places. No coloured outline."""
    c = s.c; X, W = MARGIN, CONTENT_W; p = rrect(X, y, W, h, RADIUS.card)
    c.drawPath(rrect(X, y + 7, W, h, RADIUS.card), paint(T.BLACK, .42, blur=13)); c.drawPath(rrect(X, y + 1.5, W, h, RADIUS.card), paint(T.BLACK, .34, blur=3))
    c.drawPath(p, paint(shader=linear(X, y + h, X + W, y, [NIGHT, SEA, OCEAN], [0, .55, 1]))); c.save(); c.clipPath(p, True); c.drawPath(p, paint(WHITE, .22, stroke=1.4)); c.restore(); s.changed()
    MT.sticker(s, country, X + 48, y + 47, 66); put(s, MT.tile_name(country), X + 94, y + 43, 'row'); put(s, facts, X + 94, y + 67, 'caption')
    cx, cy = X + W - 12 - 18, y + 12 + 18; c.drawCircle(cx, cy, 18, paint(INK, .72)); s.changed(); icon(s, 'x', cx, cy, 17, WHITE, weight='bold'); s.changed()
    a, b = actions; by = y + h - 16 - 50; wb = wide(b, 'body', True) + 40; w = W - 32 - 10 - wb; quiet_button(s, b, INSET + w + 10, by, wb); primary_button(s, a, INSET, by, w)      # glass first: its shadow must not grey the white


if __name__ == '__main__':
    names = spaced(CAM, NAMES | {'Cleveland', 'San José'}, gap=17); s = lifted(CAM, 'MEX', names); counts_row(s); wheel_button(s); near_chrome(s, names); assert count('MEX') == 10
    H = 160; card(s, 'mexico', MT.facts_line('mexico'), FLOAT_BOTTOM - H, H, 'Open in Places', 'Add a city'); chrome(s, 0); save(s, OUT + '02-country.png')
