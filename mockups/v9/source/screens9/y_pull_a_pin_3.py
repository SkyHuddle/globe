"""Pull a pin 3, let go: the pin is planted, a ring runs out over sea and land, pink has covered a third of Australia."""
from y_pull_a_pin_common import *


def main():
    g, rest = aus(); g, lit = aus(('AUS',)); m, line = masks(g, line=2.8); ox, oy = g.project(*SYDNEY)[:2]; np.seterr(over='ignore'); D = travel(m, ox, oy); land = m > .5
    W = float(np.quantile(D[land], .335)); k = 1 / (1 + np.exp((D - W) / 8)); f = rest.astype(np.float32); top = lit.astype(np.float32)
    ahead = np.exp(-np.clip(D - W, 0, None) / 30) * m * .55; f += (LIFT - f) * (ahead * (1 - k))[..., None]; f += (top - f) * (k * m)[..., None]        # one soft edge, no second halo
    run = 1 / (1 + np.exp((D - W * 1.22) / 26)); f += (PALE - f) * (line * np.clip(run, 0, 1) * .95)[..., None]                                       # the outline runs a little ahead
    d = arc(g, *SYDNEY); over = 1 - .50 * m; f = ring(f, d, 6.6, .32, .92 * over); f = ring(f, d, 9.8, .28, .46 * over)
    s = screen(f, g); tokyo(s); pin(s, ox / 3, oy / 3, h=31)
    fade_globe(s); counts_row(s, (20, 23, 165), colors=(PINK, WHITE, PINK)); wheel_button(s); toast(s, 'Sydney added', 'Australia sticker is waiting', ('Add date', 'Undo')); chrome(s, 0, dot=2, dot_color=PINK); save(s, OUT + '03-let-go.png')


if __name__ == '__main__': main()
