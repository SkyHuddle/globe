"""Pull a pin 1, lift-off: the Map at rest (map-tab/01, pixel for pixel); the plus has come clear of its place and is a pin; the tab bar has slid away."""
from q_pull_a_pin_common import *


def main():
    s = home(); hx, hy = HOME; c = s.c
    c.drawCircle(hx, hy, 46, paint(shader=radial(hx, hy, 46, [T.rgba(0xFF8CC6FF, .34), T.rgba(0xFF8CC6FF, .13), T.rgba(0xFF8CC6FF, 0)], [0, .58, 1]))); s.changed()
    empty_home(s); pin(s, hx - 6, hy - 44, h=92, plus=True, tilt=-5, air=True)      # over empty space: nothing below it to throw a shadow on
    hint(s, 'Drag onto the map', 201, HOME[1] + 6, 'center'); save(s, OUT + '01-lift-off.png')


if __name__ == '__main__': main()
