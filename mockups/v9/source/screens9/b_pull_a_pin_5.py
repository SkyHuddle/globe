"""Pull a pin 5, the plain version: Monterrey, one more city in Mexico. A small ring, one count ticks, a brief toast."""
from b_pull_a_pin_common import *

MTY = (25.687, -100.316)


def main():
    f = SCRATCH + 'americas.npy'; g = Globe(1206, 2622, **CAMERA)
    if not os.path.exists(f): np.save(f, g.render(VISITED, STATES))
    img = np.load(f).astype(np.float32); img = ring(img, arc(g, *MTY), 2.6, .20, .95); s = screen(img, g)
    from b_common import _markers; _markers(s, 'pins'); x, y, _ = at(s, *MTY); print('Monterrey', x, y); marker(s, x, y, 19); s.changed()
    counts(s, (19, 23, ''))
    # the last figure rolls: 4 shrinks and fades away at the top as 5 settles
    st = dict(size=44, tracking_em=-.025, **BIG); x0 = 317 - measure('165', **st) / 2; text(s, '165', x0, 98, **st); xd = x0 + measure('16', **st) + measure('5', **st) / 2
    q = skia.Paint(Alphaf=.50, ImageFilter=skia.ImageFilters.Blur(.55, .55)); s.c.saveLayer(None, q); text(s, '4', xd, 63.5, size=27, align='center', **BIG); s.c.restore(); s.changed()
    wheel_button(s); toast(s, 'Monterrey added'); sheet(s, 'rest'); save(s, OUT + '05-one-more-city.png')


if __name__ == '__main__': main()
