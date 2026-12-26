"""Pull a pin 1, lift-off: the plus has come clear of its place and turned into a pin; the tab bar has slid away."""
from w_pull_a_pin_common import *

HIDDEN = 'Cusco'                 # its marker would peek out from behind the pin


def main():
    import b_common as B; B.NAMES = {n for n in B.NAMES if n != HIDDEN}
    s = home(); hx, hy = HOME; empty_home(s)
    tip = (hx - 5, hy - 30 - 16); pin(s, *tip, h=78, plus=True, tilt=-4)
    hint(s, 'Drag onto the map', 201, HOME[1] + 6, 'center')
    save(s, OUT + '01-lift-off.png')


if __name__ == '__main__': main()
