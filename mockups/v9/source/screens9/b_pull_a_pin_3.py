"""Pull a pin 3, let go: the pin is planted, a ring runs out over the globe, pink has covered a third of Australia."""
from b_pull_a_pin_common import *


def main():
    g, rest = aus(); g, lit = aus(('AUS',)); m, line = masks(g, line=2.8); ox, oy = g.project(*SYDNEY)[:2]; np.seterr(over='ignore'); D = travel(m, ox, oy); land = m > .5
    W = float(np.quantile(D[land], .335)); k = 1 / (1 + np.exp((D - W) / 7)); print('front', W, 'filled', (k * m).sum() / m.sum())
    f = rest.astype(np.float32); top = lit.astype(np.float32)
    f += (top - f) * (k * m)[..., None]
    run = 1 / (1 + np.exp((D - W * 1.22) / 26)); f += (np.array([255, 226, 240], np.float32) - f) * (line * np.clip(run, 0, 1) * .95)[..., None]          # the outline runs a little ahead
    ahead = np.exp(-np.clip(D - W, 0, None) / 24) * (1 - k) * m; f += (np.array([255, 122, 184], np.float32) - f) * (ahead * .62)[..., None]                  # soaking in before the front
    wet = np.exp(-((D - W + 7) / 9) ** 2) * m; f += (np.array([255, 214, 233], np.float32) - f) * (wet * .62)[..., None]
    d = arc(g, *SYDNEY); sea = 1 - .84 * m; f = ring(f, d, 6.4, .34, .92 * sea); f = ring(f, d, 9.6, .30, .42 * sea)
    s = screen(f, g); tokyo(s); x, y = ox / 3, oy / 3; pin_big(s, x, y, r=8.4); s.changed()
    counts(s, (19, 23, 164)); wheel_button(s); sheet(s, 'rest'); save(s, OUT + '03-let-go.png')


if __name__ == '__main__': main()
