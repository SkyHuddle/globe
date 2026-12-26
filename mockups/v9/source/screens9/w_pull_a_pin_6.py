"""Pull a pin 6, the tap route: the pin stands still at the centre of the screen, the globe turns under it, one button adds the place."""
from w_pull_a_pin_common import *

NEAR = (('Brisbane', -27.47, 153.03, -10, 5, 'right'), ('Melbourne', -37.81, 144.96, 0, -11, 'center'))


def main():
    g, rest = aus((), ZOOM, 'zoom2-'); m, line = masks(g, line=4.2); s = screen(country_glow(rest * (1 - .27 * m[..., None]), m, line, dim=.80, tint=.13), g)
    scrim(s, 126, 212, up=True); scrim(s, 690, 800)
    for n, la, lo, ax, ay, al in NEAR:
        x, y, _ = at(s, la, lo); print(n, round(x), round(y)); s.c.drawCircle(x, y, 4.6, paint(INK)); s.c.drawCircle(x, y, 3, paint(WHITE)); s.changed()
        hint(s, n, x + ax, y + ay, al, style='caption', strong=False)
    x, y = 201, 437; s.c.drawCircle(x, y, 13, paint(WHITE, .22)); s.c.drawCircle(x, y, 13, paint(WHITE, .95, stroke=1.6)); s.changed(); pin(s, x, y, h=56)
    place_title(s, 'Sydney', 'Australia, your 20th country')
    hint(s, 'Move the globe under the pin', 201, 768, 'center', strong=False)
    quiet_button(s, 'Cancel', 16, 791, 112); primary_button(s, 'Add Sydney', 138, 791, 248)
    save(s, OUT + '06-tap-route.png')


if __name__ == '__main__': main()
