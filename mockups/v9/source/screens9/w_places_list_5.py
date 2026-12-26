"""Places with one country and one city.  python3 w_places_list_5.py"""
from w_places_list_common import *


def main():
    s = base(); header(s, None, '1 country · 1 city'); x, y, w, h = MARGIN, 140, CONTENT_W, 520
    pr = tile_open(s, 'portugal', x, y, w, h, pins=False, box=(176, 112, 350, h - 28))
    put(s, 'Portugal', INSET, y + 44, 'headline'); put(s, '1 city · Dec 2025', INSET, y + 67, 'caption', WHITE); sticker(s, 'portugal', x + 90, y + h - 94, 144)
    u, v = pr(38.72, -9.14); pin(s, u, v, 34); put(s, 'Lisbon', u + 18, v - 13, 'body', INK, strong=True)
    y += h + TILE_GAP; p = rrect(x + 1, y + 1, w - 2, TILE_H - 2, RADIUS.card - 1); P = paint(WHITE, .46, stroke=1.6); P.setPathEffect(skia.DashPathEffect.Make([7, 6], 0)); s.c.drawPath(p, P); s.changed()
    plus_disc(s, x + 48, y + TILE_H / 2, 40); put(s, 'Where else have you been?', x + 94, y + TILE_H / 2 + 6, 'body', WHITE, strong=True)
    done(s, '07-one-country.png')


if __name__ == '__main__': main()
