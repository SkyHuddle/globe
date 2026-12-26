"""09 A city row swiped left: everything else steps back, the row is one flat strip with its two actions. 09b the moment after."""
from y_places_open_common import *


def swiped():
    s, y, b, py, P = uk_page(UK); header(s); fade_bottom(s, 762, 789); chrome(s, 1); dim(s, .50)
    j = [q['name'] for q in UK].index('Bath'); yy = py + j * ROW; x, x1 = X + 6, RIGHT - 6; tone = 0xFF23262E; r = RADIUS.tile; c = s.c
    c.drawPath(rrect(x, yy + 3, x1 - x, ROW, r), paint(T.BLACK, .5, blur=9)); c.drawPath(rrect(x, yy, x1 - x, ROW, r), paint(tone)); c.drawPath(rrect(x + .5, yy + .5, x1 - x - 1, ROW - 1, r - .5), paint(WHITE, .18, stroke=1)); s.changed()
    b2 = yy + 27.6; put(s, 'Bath', TXT, yy + 28, 'body'); fig(s, 2026, X + 126, b2, align='right')
    e0, r0 = X + 146, x1 - 108
    for q in (e0, r0): c.drawRect(skia.Rect.MakeXYWH(q, yy + 10, 1, ROW - 20), paint(WHITE, .20))
    put(s, 'Edit date', (e0 + r0) / 2, b2, 'caption', align='center', strong=True); cx = (r0 + x1) / 2; w = wide('Remove', 'caption', True); icon(s, 'trash', cx - w / 2 - 3, yy + 22, 17, RED, weight='bold'); s.changed(); put(s, 'Remove', cx + 11, b2, 'caption', RED, 'center', strong=True)
    save(s, OUT + '09-remove-a-place.png')


def removed():
    C = [q for q in UK if q['name'] != 'Bath']; s, y, b, py, P = uk_page(C); print('brazil', b + 6, b + 84); header(s); fade_bottom(s, 656, 711); toast(s, 'Bath removed', action='Undo'); chrome(s, 1); save(s, OUT + '09b-removed.png')


if __name__ == '__main__': swiped(); removed()
