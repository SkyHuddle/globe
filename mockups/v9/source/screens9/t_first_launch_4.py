"""First launch 4 (tabs version), the fifty states: a tile map of 44 pt squares under the real map.  python3 t_first_launch_4.py"""
from t_first_launch_common import *
from scenes.globe4b import _state_rings
from r2_04_zoom_country import halo_text

# Eight wide. Every neighbour a person would look for is beside, above or below: IN beside IL, LA between TX and MS, FL under GA, the coast down the right.
TILES = ['AK . . . . VT NH ME', 'WA MT ND MN WI MI NY MA', 'OR ID SD IA IL IN CT RI', 'NV WY NE MO KY OH PA NJ', 'CA UT CO KS TN WV MD DE', '. AZ NM OK AR VA NC .', '. . TX LA MS AL GA SC', 'HI . . . . . FL .']
TWELVE = 'IL WI MI IN OH NY FL TX CA AZ UT CO'.split()
R = 485; CAMERA = dict(cx=603, cy=(130 + R) * 3, radius=R * 3, lat0=-10, lon0=-96.5, roll_deg=0)
Z, G_, X, Y = 44.25, 4, 10, 393


def main():
    flat = [t for r in TILES for t in r.split() if t != '.']; assert len(flat) == len(set(flat)) == 50, len(flat)
    s = Screen(); g, px = globe(CAMERA, ('USA',), TWELVE); blit(s, px); fade(s, 318, 354, 0, 1); black(s, 353.6, 874)
    p = skia.Path()                                      # the one just ticked: a stronger edge, its name above it so its shape stays in view
    for poly in _state_rings('CO'):
        for r in poly: p.addPoly([skia.Point(*(float(v) / 3 for v in g.project(la, lo)[:2])) for lo, la in r], True)
    s.c.drawPath(p, paint(T.BLACK, .45, stroke=4.4, blur=1.6)); s.c.drawPath(p, paint(0xFFFF5747)); s.c.drawPath(p, paint(T.WHITE, stroke=2.4)); s.changed(); b = p.getBounds()
    halo_text(s, 'Colorado', b.centerX(), b.top() - 7, 18, 'center', width='semiexpanded'); s.changed()
    counts_row(s, (('19', 'countries'), ('12', 'of 50 states'), ('1', 'city')), live=1)
    text(s, 'And which states?', 201, Y - 19, align='center', **HEAD); y = Y
    for r in TILES:
        for i, t in enumerate(r.split()):
            if t == '.': continue
            xx = X + i * (Z + G_); on = t in TWELVE; s.c.drawPath(rrect(xx, y, Z, Z, 11), paint(NA if on else TILE)); cx = xx + Z / 2
            if t == 'IL': icon(s, 'house', cx, y + 11.8, 13.5, INK, weight='fill')
            elif on: check(s, cx, y + 12, 4.4, INK, 2.6)
            text(s, t, cx, y + (36 if on else 28.6), size=18, align='center', color=INK if on else T.WHITE, tracking_em=.0, **BIG)
        y += Z + G_
    s.changed(); print('tiles end', y - G_)
    dark_glass(s, 21, 791, 62, 62, tint=.60); dark_glass(s, 95, 791, 286, 62, tint=.60); icon(s, 'magnifying-glass', 52, 822, 25, T.WHITE)
    text(s, 'Done', 238, 829, size=20, align='center', **BIG); s.changed(); finish(s, '04-us-states.png')


if __name__ == '__main__': main()
