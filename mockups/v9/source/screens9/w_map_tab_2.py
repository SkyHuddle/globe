"""Map tab 2: Mexico tapped. The camera brings it to the middle, its neighbours go quiet, and a short coral card sits just under it."""
from w_map_tab_common import *
from b_common import _markers, _lift, _render, _g4
CAM = dict(cx=603, cy=414 + 2050, radius=2050, lat0=-9.5, lon0=-99, roll_deg=-2)


def lifted(cam, iso, names):
    """b_common.globe_screen(highlight=...) with the neighbours quieter, so only one country is in full colour."""
    cls = type('Lit', (Globe,), dict(shade=dict(_g4.SHADE, **{iso: _g4.CONTINENT[_g4.CONT[iso]]})))
    g = cls(1206, 2622, **cam); g._cam = dict(cam); s = Screen(); s.globe = g; isos = [k for k, *_ in COUNTRIES]
    a = _render(g, [k for k in isos if k != iso])[..., :3].astype(np.float32); lum = a.mean(-1, keepdims=True)
    warm = np.clip((a[..., :1] - a[..., 2:3]) / 90, 0, 1)                     # coloured land, not sea
    a = a + (lum * .92 + 6 - a) * (.55 * warm); s.blit(np.clip(a, 0, 255).astype(np.uint8), 0, 0)
    b_common.NAMES = names; _markers(s, 'pins', skip=iso); _lift(s, iso, isos); space(s); return s


if __name__ == '__main__':
    names = spaced(CAM, NAMES | {'Cleveland', 'San José'}, gap=17); print({'Cleveland', 'San José'} - names)
    s = lifted(CAM, 'MEX', names); counts_row(s); wheel_button(s); near_chrome(s, names); c = s.c
    X, W, H = MARGIN, CONTENT_W, 160; y = FLOAT_BOTTOM - H
    c.drawPath(rrect(X, y + 7, W, H, RADIUS.card), paint(T.BLACK, .38, blur=13)); c.drawPath(rrect(X, y + 1.5, W, H, RADIUS.card), paint(T.BLACK, .28, blur=3))
    c.drawPath(rrect(X, y, W, H, RADIUS.card), paint(CORAL)); s.changed()
    put_sticker(s, 'mexico', 61, y + 47, 62)
    assert count('MEX') == 10
    put(s, 'Mexico', 102, y + 44, 'headline', INK); put(s, '10 cities · Mar 2026', 102, y + 67, 'caption', T.rgba(INK, .86))
    round_button(s, 'x', X + W - 12 - 18, y + 12 + 18, on='colour')
    b = y + H - 16 - 50; primary_button(s, 'See all 10 cities', INSET, b, 194, on='colour'); quiet_button(s, 'Add a city', INSET + 204, b, 134, on='colour')
    chrome(s, 0); save(s, OUT + '02-country.png')
