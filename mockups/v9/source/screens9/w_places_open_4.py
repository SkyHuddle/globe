"""Places 09: a city row swiped left (09), and the moment after it is removed (09b)."""
from w_places_open_common import *


def swiped():
    s = newscreen(); C = by_latest(tile_cities('united_kingdom')); n = ORDER.index('united_kingdom'); tile_bar(s, ORDER[n - 1], Y0)
    y1, py, _ = uk(s, Y0 + TILE_H + TILE_GAP, C, UK_FACTS.format(8)); tile_bar(s, ORDER[n + 1], y1 + TILE_GAP); tile_bar(s, ORDER[n + 2], y1 + 2 * TILE_GAP + TILE_H)
    j = [q['name'] for q in C].index('Bath'); yy = py + j * ROW
    # the held row lifts off the panel and unrolls over the map, across the whole card: its two actions follow the finger in from the right
    x, w, r = PX, RIGHT - 10 - PX, 14; strip = rrect(x, yy, w, ROW, r); cut = x + w - 86; c = s.c
    c.drawPath(rrect(x, yy + 3, w, ROW, r), paint(T.BLACK, .45, blur=8)); c.drawPath(strip, paint(0xFF383A42)); c.save(); c.clipPath(strip, True); c.drawRect(skia.Rect.MakeLTRB(cut, yy, x + w, yy + ROW), paint(RED))
    fx, fy = PX + 77, yy + 22
    c.drawRect(skia.Rect.MakeLTRB(fx, fy - 17, PX + PW + 16, fy + 17), paint(shader=linear(fx, 0, PX + PW + 16, 0, [T.rgba(WHITE, .20), T.rgba(WHITE, 0)]))); c.restore(); s.changed()
    c.drawPath(strip, paint(WHITE, .22, stroke=.8)); s.changed()
    city_rows(s, [C[j]], PX, yy, PW); put(s, 'Edit date', (PX + PW + cut) / 2, yy + 27.4, 'caption', align='center'); put(s, 'Remove', cut + 43, yy + 27.4, 'caption', align='center', strong=True)
    c.drawRect(skia.Rect.MakeXYWH(PX + PW, yy + 10, 1, 24), paint(WHITE, .22))
    c.drawPath(capsule(fx - 17, fy - 17, 34, 34), paint(0xFFA4A6AD)); c.drawPath(capsule(fx - 16.25, fy - 16.25, 32.5, 32.5), paint(WHITE, .9, stroke=1.5)); s.changed()
    header(s); done(s, '09-remove-a-place.png')


def removed():
    s = newscreen(); C = [q for q in by_latest(tile_cities('united_kingdom')) if q['name'] != 'Bath']; assert len(C) == 7; n = ORDER.index('united_kingdom'); tile_bar(s, ORDER[n - 1], Y0)
    y1, *_ = uk(s, Y0 + TILE_H + TILE_GAP, C, UK_FACTS.format(7)); tile_bar(s, ORDER[n + 1], y1 + TILE_GAP); print('brazil ends', y1 + TILE_GAP + TILE_H)
    header(s); fade_bottom(s, 735, 787); toast(s, 'Bath removed', action='Undo'); chrome(s, 1); save(s, OUT + '09b-removed.png')


if __name__ == '__main__': swiped(); removed()
