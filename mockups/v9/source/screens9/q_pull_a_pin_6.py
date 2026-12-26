"""Pull a pin 6, the tap route: the pin hovers still at the centre of the screen, the globe turns under it, one button adds the place.
The same close-up as map-tab/02 and 07: the ball's lit edge stands under the title, and the sea runs on to the foot of the screen under navy glass."""
from q_pull_a_pin_common import *
NEAR = (('Brisbane', -27.47, 153.03, 11, 5, 'left'), ('Melbourne', -37.81, 144.96, -14, 27, 'right'), ('Cairns', -16.92, 145.77, 11, 5, 'left'))


def main():
    g, rest = globe(CLOSE); m, line = masks(g, line=6.6); s = on(offered(rest, m, line, dim=.90), g)
    one_glass(s)
    for n, la, lo, ax, ay, al in NEAR:
        x, y, _ = at(s, la, lo); print(n, round(x), round(y)); s.c.drawCircle(x, y, 4.6, paint(INK)); s.c.drawCircle(x, y, 3, paint(WHITE)); s.changed(); hint(s, n, x + ax, y + ay, al, style='caption', strong=False)
    x, y = 201, 437; s.c.drawCircle(x, y, 13, paint(WHITE, .20)); s.c.drawCircle(x, y, 13, paint(WHITE, .95, stroke=1.6)); s.changed(); pin(s, x, y - 9, h=44, ground=(x, y))
    place_title(s, 'Sydney', 'Australia, your 20th country')
    hint(s, 'Move the globe under the pin', 201, 750, 'center'); put(s, 'Double-tap to get closer', 201, 772, 'caption', T.rgba(WHITE, .86), 'center')
    quiet_button(s, 'Cancel', 16, 797, 112); primary_button(s, 'Add Sydney', 136, 797, 250); save(s, OUT + '06-tap-route.png')


if __name__ == '__main__': main()
