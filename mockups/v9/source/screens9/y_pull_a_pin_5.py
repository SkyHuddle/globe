"""Pull a pin 5, the plain version: Monterrey, one more city in Mexico. One small ring, the count one higher, the toast with Add date and Undo."""
from y_pull_a_pin_common import *

MTY = (25.687, -100.316)


def main():
    b = globe_screen(counts=None, markers=None); g = b.globe; m, _ = masks(g, 'MEX')
    img = b.snapshot()[..., :3].astype(np.float32); d = arc(g, *MTY); img = ring(img, d, 2.5, .18, .85); s = Screen(); s.blit(np.clip(img + .5, 0, 255).astype(np.uint8)); s.globe = g; s.changed()
    map_pins(s, FLOAT_BOTTOM - 56); x, y, _ = at(s, *MTY); print('Monterrey', x, y); hint(s, 'Monterrey', x + 24, y - 19, style='caption', strong=True); pin(s, x, y, h=28)
    counts_row(s, (19, 23, 165), colors=(WHITE, WHITE, COL['NA'])); wheel_button(s); toast(s, 'Monterrey added', action=('Add date', 'Undo')); chrome(s, 0); save(s, OUT + '05-one-more-city.png')


if __name__ == '__main__': main()
