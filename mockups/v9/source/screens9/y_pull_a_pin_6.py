"""Pull a pin 6, the tap route: the pin stands still at the centre of the screen, the globe turns under it, one button adds the place."""
from y_pull_a_pin_common import *

NEAR = (('Brisbane', -27.47, 153.03, 11, 5, 'left'), ('Melbourne', -37.81, 144.96, -10, 5, 'right'), ('Cairns', -16.92, 145.77, -10, 5, 'right'))


def crisp(a, m):
    """Fine hills the globe's picture is too coarse to hold at this distance (it is stretched about two and a half times). Invented: a stand-in for real map tiles."""
    rng = np.random.default_rng(5); z = np.zeros(m.shape, np.float32)
    for sig, k in ((7, 1.), (3.6, .8), (1.9, .6)):
        n = ndi.gaussian_filter(rng.standard_normal(m.shape).astype(np.float32), (sig, sig * 1.5)); n /= n.std(); z += k * sig * (1 - np.abs(np.tanh(n)))
    gy, gx = np.gradient(z); lit = .66 * gx + .75 * gy; lit /= np.quantile(np.abs(lit), .97); f = a.astype(np.float32); soft = ndi.gaussian_filter(f, (2.2, 2.2, 0)); f = f + (f - soft) * 1.1
    return np.clip(f * (1 + .13 * np.tanh(lit) * m)[..., None], 0, 255)


def main():
    g, rest = aus((), ZOOM, 'zoom3-'); m, line = masks(g, line=3.6); base = crisp(rest, ndi.gaussian_filter(m, 1.2))
    s = screen(country_glow(base * (1 - .20 * m[..., None]), m, line, dim=.80, tint=.24), g)
    scrim(s, 126, 212, up=True); scrim(s, 632, 722)
    for n, la, lo, ax, ay, al in NEAR:
        x, y, _ = at(s, la, lo); print(n, round(x), round(y)); s.c.drawCircle(x, y, 4.6, paint(INK)); s.c.drawCircle(x, y, 3, paint(WHITE)); s.changed()
        hint(s, n, x + ax, y + ay, al, style='caption', strong=False)
    x, y = 201, 437; s.c.drawCircle(x, y, 13, paint(WHITE, .22)); s.c.drawCircle(x, y, 13, paint(WHITE, .95, stroke=1.6)); s.changed(); pin(s, x, y, h=50)
    place_title(s, 'Sydney', 'Australia, your 20th country')
    hint(s, 'Move the globe under the pin', 201, 750, 'center'); put(s, 'Double-tap to get closer', 201, 772, 'caption', TEXT_2, 'center')
    quiet_button(s, 'Cancel', 16, 797, 112); primary_button(s, 'Add Sydney', 138, 797, 248)
    save(s, OUT + '06-tap-route.png')


if __name__ == '__main__': main()
