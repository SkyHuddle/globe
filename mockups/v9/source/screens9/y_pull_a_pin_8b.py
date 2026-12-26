"""Pull a pin 8b, a near miss: the pin fell in the water beside a small island. It stays where it fell and the message offers the nearest place."""
from y_pull_a_pin_common import *

DROP, HAMILTON = (38.2, -57.5), (32.29, -64.78)


def main():
    b = globe_screen(counts=None, markers=None); g = b.globe; img = b.snapshot()[..., :3].astype(np.float32); d = arc(g, *DROP)
    img = ring(img, d, 3.4, .20, .60); s = Screen(); s.blit(np.clip(img + .5, 0, 255).astype(np.uint8)); s.globe = g; s.changed()
    map_pins(s, FLOAT_BOTTOM - 72); x, y, _ = at(s, *DROP); hx, hy, _ = at(s, *HAMILTON); print(x, y, hx, hy)
    s.c.drawCircle(hx, hy, 5, paint(INK)); s.c.drawCircle(hx, hy, 3.4, paint(WHITE)); s.changed(); a = np.arctan2(y - hy, x - hx)
    for k in range(1, 9):
        r = 7 + 5.6 * k
        if r < np.hypot(x - hx, y - hy) - 3: s.c.drawCircle(hx + np.cos(a) * r, hy + np.sin(a) * r, 1.15, paint(WHITE, .9))
    s.changed(); hint(s, 'Hamilton', hx, hy + 22, 'center', style='caption', strong=True); pin(s, x, y, h=34)
    counts_row(s); wheel_button(s); toast(s, 'No place there', 'Nearest: Hamilton, Bermuda', 'Add'); chrome(s, 0); save(s, OUT + '08b-near-miss.png')


if __name__ == '__main__': main()
