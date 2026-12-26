"""Navigation 1, Passport in your pocket: no tab bar; the real passport peeks out of the bottom edge.  python3 screens/c_navigation_1.py"""
from c_navigation_common import *
from kit import nav
from kit.nav4 import add_button4

W, X, Y, TILT = 150, 125, 709, -5.

def main():
    s = map_scene()
    nav.dark_glass(s, 21, 791, 62, 62); nav._seen(s, 'list', 41, 812, 22, 20, T.WHITE); p = paint(T.WHITE, stroke=3.1)   # as heavy as the plus
    for dy in (-8, 0, 8): s.c.drawCircle(42, 822 + dy, 2.0, paint(T.WHITE)); s.c.drawLine(49.5, 822 + dy, 63, 822 + dy, p)
    s.changed(); add_button4(s)
    passport(s, X, Y, W, TILT); finish(s, '01-passport-in-your-pocket.png')

if __name__ == '__main__': main()
