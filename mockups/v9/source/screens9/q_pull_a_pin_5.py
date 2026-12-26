"""Pull a pin 5, the plain version: Monterrey, one more city in Mexico. The map as it is after the ball has grown toward the finger (map-tab/01b, its very pins); one small ring, one count."""
from q_pull_a_pin_common import *
MTY = (25.687, -100.316)


def main():
    names = fair(TOUCHED); g = Globe(1206, 2622, **TOUCHED); mx, my = (v / 3 for v in g.project(*MTY)[:2])
    away = {c['name'] for c in cities() for p in [g.project(c['lat'], c['lon'])] if c['name'] in names and (p[1] / 3 > FLOAT_BOTTOM - 56 - 4 or (abs(p[0] / 3 - mx) < 22 and -16 < my - p[1] / 3 < 40) or (0 < p[0] / 3 - mx < 125 and -10 < p[1] / 3 - my < 14))}
    print('Monterrey', mx, my, 'left out', sorted(away)); seat(names - away); img = globe_screen(TOUCHED, counts=None, markers=None).snapshot()[..., :3].astype(np.float32); d = arc(g, *MTY)
    img = sphere_ring(img, g, d, 2.7, .16, .42, .85); s = on(img, g); G._B._markers(s, 'pins'); x, y, _ = at(s, *MTY); hint(s, 'Monterrey', x + 23, y + 4, style='caption', strong=True); marker(s, x, y, 30)
    one_glass(s); counts_row(s, (19, 23, 165), colors=(WHITE, WHITE, COL['NA'])); wheel_button(s); toast(s, 'Monterrey added', action=('Add date', 'Undo')); chrome(s, 0); save(s, OUT + '05-one-more-city.png')


if __name__ == '__main__': main()
