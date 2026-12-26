"""Pull a pin 5, the plain version: Monterrey, one more city in Mexico. One small ring, the last figure rolls, a brief toast."""
from t_pull_a_pin_common import *

MTY = (25.687, -100.316)
ST = dict(size=44, tracking_em=-.025, **BIG); BASE = 98; UP, LEFT = 8, .36        # the old figure has gone up 8 pt and is about two thirds gone


def roll(s, cx, still='16', old='4', new='5'):
    """The last figure turns in place: the 5 has just arrived, whole and readable, and the 4 is still fading behind it, inside the number's own line."""
    x0 = cx - measure(still + new, **ST) / 2; text(s, still, x0, BASE, **ST); xd = x0 + measure(still, **ST) + measure(new, **ST) / 2; c = s.c
    c.saveLayer(None, skia.Paint(Alphaf=LEFT, ImageFilter=skia.ImageFilters.Blur(.15, .5))); text(s, old, xd, BASE - UP, align='center', **ST); c.restore()
    text(s, new, xd, BASE, align='center', **ST); s.changed()


def main():
    b = globe_screen(counts=None, markers=None); g = b.globe                 # the Map tab's own cached globe (v5 used an older picture that did not match its markers)
    img = b.snapshot()[..., :3].astype(np.float32); img = ring(img, arc(g, *MTY), 2.6, .20, .95); s = screen(img, g)
    from b_common import _markers; _markers(s, 'pins'); x, y, _ = at(s, *MTY); print('Monterrey', x, y); marker(s, x, y, 19); s.changed()
    counts(s, (19, 23, '')); roll(s, 317); wheel_button(s); toast(s, 'Monterrey added'); chrome(s, 0); save(s, OUT + '05-one-more-city.png')


if __name__ == '__main__': main()
