"""Pull a pin 8b, a near miss: the pin fell in the water beside a small island. It floats where it fell and the message offers the nearest place. The map as in 5."""
from q_pull_a_pin_common import *
DROP, HAMILTON = (38.0, -58.5), (32.29, -64.78)


def main():
    names = fair(TOUCHED); g = Globe(1206, 2622, **TOUCHED); away = {c['name'] for c in cities() if c['name'] in names and g.project(c['lat'], c['lon'])[1] / 3 > FLOAT_BOTTOM - 72 - 4}; print('left out', sorted(away)); seat(names - away)
    img = globe_screen(TOUCHED, counts=None, markers=None).snapshot()[..., :3].astype(np.float32); d = arc(g, *DROP); img = sphere_ring(img, g, d, 3.6, .16, .42, .85); s = on(img, g); G._B._markers(s, 'pins')
    x, y, _ = at(s, *DROP); hx, hy, _ = at(s, *HAMILTON); print(x, y, hx, hy)
    s.c.drawCircle(hx, hy, 5, paint(INK)); s.c.drawCircle(hx, hy, 3.4, paint(WHITE)); s.changed(); a = np.arctan2(y - hy, x - hx)
    for k in range(1, 12):
        r = 7 + 5.6 * k
        if r < np.hypot(x - hx, y - hy) - 5: s.c.drawCircle(hx + np.cos(a) * r, hy + np.sin(a) * r, 1.15, paint(WHITE, .9))
    s.changed(); hint(s, 'Hamilton', hx, hy + 22, 'center', style='caption', strong=True); pin(s, x, y - 9, h=40, ground=(x, y))
    one_glass(s); counts_row(s); wheel_button(s); toast(s, 'No place there', 'Nearest: Hamilton, Bermuda', 'Add'); chrome(s, 0); save(s, OUT + '08b-near-miss.png')


if __name__ == '__main__': main()
