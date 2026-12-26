"""Pull a pin 8, dropped on the sea: nothing there, so the ball is back at rest and the pin is on its way to its place, turning into the plus again."""
from q_pull_a_pin_common import *
DROP = (24, -42)                                             # open Atlantic


def main():
    b = globe_screen(counts=None); g = b.globe; img = b.snapshot()[..., :3].astype(np.float32); d = arc(g, *DROP)
    img = sphere_ring(img, g, d, 5.2, .30, .9, .80); img = sphere_ring(img, g, d, 9.2, .30, .9, .32); s = on(img, g)
    x0, y0, _ = at(s, *DROP); print('drop', x0, y0); x1, y1 = HOME
    P = np.array([[x0, y0], [x0 + 74, y0 - 40], [x1 + 4, y0 + 90], [x1, y1]]); B = lambda t: ((1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t ** 3) @ P      # leaves the sea upwards, falls into the ring
    counts_row(s); wheel_button(s); toast(s, 'No place there', 'Drop it on land'); tab_bar(s, 0); empty_home(s)
    for k, (u, al) in enumerate(((.16, .16), (.30, .28), (.43, .42))): x, y = map(float, B(u)); pin(s, x, y + 14 + 3 * k, h=36 + 5 * k, tilt=-6 - 3 * k, alpha=al)      # where it was a moment ago
    x, y = map(float, B(.55)); print('pin', x, y); pin(s, x, y + 24, h=62, plus=True, tilt=-15, air=True); save(s, OUT + '08-dropped-on-the-sea.png')


if __name__ == '__main__': main()
