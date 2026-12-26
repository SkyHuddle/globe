"""First launch 8 (v7), some days later in Places: the one quiet offer to look through the photo library.  python3 w_first_launch_8.py"""
from w_first_launch_places import *


def print_(s, cx, cy, tilt, sky, land, w=40, h=46):
    """A small paper photo: sky, sun, hills. Nobody's real picture."""
    c = s.c; c.save(); c.translate(cx, cy); c.rotate(tilt); c.drawPath(rrect(-w / 2, -h / 2 + 1.5, w, h, 5), paint(T.BLACK, .5, blur=3)); c.drawPath(rrect(-w / 2, -h / 2, w, h, 5), paint(0xFFFFFFFF))
    x0, y0, W, HH = -w / 2 + 3, -h / 2 + 3, w - 6, h - 12; c.clipPath(rrect(x0, y0, W, HH, 3), True); c.drawRect(skia.Rect.MakeXYWH(x0, y0, W, HH), paint(sky)); c.drawCircle(x0 + W * .70, y0 + HH * .32, 4.6, paint(0xFFFFF3C9))
    p = skia.Path(); p.moveTo(x0, y0 + HH); p.lineTo(x0, y0 + HH * .66); p.lineTo(x0 + W * .30, y0 + HH * .36); p.lineTo(x0 + W * .55, y0 + HH * .72); p.lineTo(x0 + W * .74, y0 + HH * .54); p.lineTo(x0 + W, y0 + HH * .80); p.lineTo(x0 + W, y0 + HH); p.close(); c.drawPath(p, paint(land)); c.restore(); s.changed()


def main():
    s = Screen(); header(s, '19 countries · 6 cities'); y = TOP; h = 224
    s.c.drawPath(rrect(MARGIN, y, CONTENT_W, h, RADIUS.card), paint(TILE)); s.changed()
    print_(s, 52, y + 47, -13, 0xFF9B8CFF, 0xFF2B2360); print_(s, 92, y + 46, 11, 0xFFFF9A3D, 0xFF6B2A14); print_(s, 72, y + 43, -2, 0xFF3E8BFF, 0xFF0E5A3C); marker(s, 72, y + 50, 24); s.changed()
    put(s, 'Find the places', 128, y + 35, 'row'); put(s, 'in your photos', 128, y + 59, 'row'); put(s, 'Photos stay on your phone', 128, y + 81, 'caption', TEXT_2)
    quiet_button(s, 'No thanks', INSET, y + 158, CONTENT_W - 32); primary_button(s, 'Look through my photos', INSET, y + 100, CONTENT_W - 32)
    stack(s, y + h + 12, [('USA', '23 states · 3 cities', None, True), ('MEX', '2 cities', 'Mar 2026'), ('ITA', '1 city', None), ('CAN', 'Add your first city')])
    fade_bottom(s); chrome(s, 1); done(s, '08-photos-later.png')


if __name__ == '__main__': main()
