"""Places, the order menu open.  python3 w_places_list_4.py"""
from w_places_list_common import *
from w_places_list_1 import draw


def main():
    s = draw(); fade(s); chrome(s, 1); s.c.drawRect(skia.Rect.MakeWH(402, 874), paint(T.rgba(GROUND, .58))); s.changed()
    order_button(s, 'Latest first', open_=True)
    x, y, w, rh = 166, 189, 220, 48; h = 4 * rh + 12; glass(s, x, y, w, h, RADIUS.card)
    for i, t in enumerate(('Latest first', 'By continent', 'A to Z', 'Most cities')):
        yy = y + 6 + i * rh
        if i: hairline(s, x + 52, x + w - 20, yy)
        if i == 0: icon(s, 'check', x + 30, yy + 24, 18, WHITE, weight='bold')
        put(s, t, x + 52, yy + 30, 'body', WHITE, strong=i == 0)
    save(s, OUT + '06-order-menu.png')


if __name__ == '__main__': main()
