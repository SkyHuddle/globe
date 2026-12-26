"""Pull a pin 4, a new country: Australia pink, 20 / 23 / 165, the one toast with the sticker news, the pink dot on the Passport tab. (x: the message now offers Add date beside Undo; replaces w_pull_a_pin_4.py)"""
from w_pull_a_pin_common import *


def landed():
    g, lit = aus(('AUS',)); s = screen(lit, g); tokyo(s); x, y, _ = at(s, *SYDNEY); put(s, 'Sydney', x - 13, y - 12, 'caption', INK, 'right', strong=True); pin(s, x, y, h=28); return s


def main():
    s = landed(); counts_row(s, (20, 23, 165), colors=(PINK, WHITE, WHITE)); wheel_button(s)
    toast(s, 'Sydney added', 'Australia sticker is waiting', ('Add date', 'Undo')); chrome(s, 0, dot=2, dot_color=PINK); save(s, OUT + '04-new-country.png')


if __name__ == '__main__': main()
