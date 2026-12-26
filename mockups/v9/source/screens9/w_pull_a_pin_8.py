"""Pull a pin 8, dropped on the sea: nothing there, so the pin is half way back to its place, turning into the plus again."""
from w_pull_a_pin_common import *

DROP = (33.5, -57.0)                     # open Atlantic


def main():
    b = globe_screen(counts=None, markers=None); g = b.globe; img = b.snapshot()[..., :3].astype(np.float32); d = arc(g, *DROP)
    img = ring(img, d, 3.0, .22, .60); img = ring(img, d, 5.2, .24, .28); s = Screen(); s.blit(np.clip(img + .5, 0, 255).astype(np.uint8)); s.globe = g; s.changed()
    from b_common import _markers; _markers(s, 'pins'); x0, y0, _ = at(s, *DROP); print('drop', x0, y0); x1, y1 = HOME
    # the way home: a bend that leaves the sea upwards and falls into the ring
    P = np.array([[x0, y0], [x0 + 74, y0 - 30], [x1 + 6, y0 + 110], [x1, y1]]); B = lambda t: ((1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t ** 3) @ P
    counts_row(s); wheel_button(s); toast(s, 'No place there'); tab_bar(s, 0); empty_home(s)
    T1 = .56
    for k, (u, al) in enumerate(((.17, .16), (.31, .28), (.44, .42))): x, y = map(float, B(u)); pin(s, x, y + 14 + 3 * k, h=34 + 5 * k, plus=False, tilt=-6 - 3 * k, alpha=al)      # where it was a moment ago
    x, y = map(float, B(T1)); print('pin', x, y); pin(s, x, y + 24, h=54, plus=True, tilt=-15)
    save(s, OUT + '08-dropped-on-the-sea.png')


if __name__ == '__main__': main()
