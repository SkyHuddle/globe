"""07 One country, one city: the ordinary opened card, and one dashed invitation under it."""
from y_places_list_common import *
import y_places_open_common as O
if __name__ == '__main__':
    O.fine(); s = base(); header(s, None, '1 country · 1 city'); y, h = 140, 402; C = [q for q in tile_cities('portugal') if q['name'] == 'Lisbon']; C = [dict(C[0], years=[2025])]
    b, _, P = O.country_card(s, 'portugal', y, C, '1 city · Dec 2025', h=h, box=(214, 88, 356, h - 72), pinh=24, tag='-10m-c', full=190, clear=236)
    u, v = P['Lisbon']; w = wide('Lisbon', 'caption', True) + 20; s.c.drawPath(capsule(u + 12, v - 29, w, 28), paint(INK, .92)); s.changed(); put(s, 'Lisbon', u + 12 + w / 2, v - 9.6, 'caption', align='center', strong=True)
    y = b + 12; p = rrect(X + 1, y + 1, W - 2, TILE_H - 2, RADIUS.card - 1); Q = paint(WHITE, .46, stroke=1.6); Q.setPathEffect(skia.DashPathEffect.Make([7, 6], 0)); s.c.drawPath(p, Q); s.changed()
    icon(s, 'plus', X + 48, y + 39, 20, WHITE, weight='bold'); put(s, 'Where else have you been?', X + 94, y + 45, 'body', strong=True); done(s, '07-one-country.png')
