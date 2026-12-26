"""Navigation 3, One bar: a field that both adds and finds, with Places and Passport beside it.  python3 screens/c_navigation_3.py"""
from c_navigation_common import *
from kit import nav

def main():
    s = map_scene(); x, y, w, h = 21, 787, 360, 66; nav.dark_glass(s, x, y, w, h)
    s.c.drawPath(capsule(x + 6, y + 6, 210, h - 12), paint(T.WHITE, .17)); s.changed()
    plus(s, x + 33, y + h / 2, 9.4, 3.1); nav._seen(s, 'field', x + 54, y + 25, 130, 14, T.WHITE)
    text(s, 'Add or find a place', x + 53, y + h / 2 + 5.8, size=16, weight='semibold', **MONA)
    for cx, name, lab, z in ((x + 249, 'map-pin', 'Places', 26), (x + 313, 'passport', 'Passport', 25.5)):
        icon(s, name, cx, y + 25, z, T.WHITE, weight='fill'); nav._seen(s, lab, cx - 22, y + 43, 44, 11, T.WHITE)
        text(s, lab, cx, y + 52, size=12, weight='semibold', align='center', **MONA)
    finish(s, '03-one-bar.png')

if __name__ == '__main__': main()
