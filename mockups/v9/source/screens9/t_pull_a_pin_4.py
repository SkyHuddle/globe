"""Pull a pin 4, a new country: Australia pink, 20 / 23 / 165, Sydney added with Undo, the pink dot on the Passport tab."""
from t_pull_a_pin_common import *


def main():
    g, lit = aus(('AUS',)); s = screen(lit, g); tokyo(s); x, y, _ = at(s, *SYDNEY); marker(s, x, y); s.changed()
    counts(s, (20, 23, 165), (PINK, T.WHITE, T.WHITE)); wheel_button(s)
    toast_new(s, 'Sydney added', ('Your Australia sticker is waiting', 'in your passport')); chrome(s, 0, dot=2); save(s, OUT + '04-new-country.png')


if __name__ == '__main__': main()
