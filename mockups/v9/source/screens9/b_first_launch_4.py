"""First launch 4, the fifty states: a tile map of 44 pt squares under the real map.  python3 b_first_launch_4.py"""
from b_first_launch_common import *
from r2_04_zoom_country import halo_text

TILES = ['AK . . . . VT NH ME', 'WA MT ND MN WI MI NY MA', 'OR ID SD IA IL OH CT RI', 'NV WY NE MO IN PA NJ .', 'CA UT CO KS KY WV MD DE', '. AZ NM OK TN VA NC .', 'HI . TX AR MS AL GA SC', '. . . LA . . FL .']
TWELVE = 'IL WI MI IN OH NY FL TX CA AZ UT CO'.split()
R = 430; CAMERA = dict(cx=603, cy=(134 + R) * 3, radius=R * 3, lat0=-7, lon0=-96.5, roll_deg=0)
Z, G_, X = 44.25, 4, 10


def main():
    flat = [t for r in TILES for t in r.split() if t != '.']; assert len(flat) == len(set(flat)) == 50, len(flat)
    s = Screen(); g, px = globe(CAMERA, ALL19, TWELVE); blit(s, px); fade(s, 292, 352, 0, 1); s.c.drawRect(skia.Rect.MakeLTRB(0, 351.6, 402, 874), paint(T.BLACK)); s.changed()
    x, y, *_ = g.project(39.0, -105.5); halo_text(s, 'Colorado', x / 3, y / 3 + 6, 17, 'center', width='semiexpanded'); s.changed()
    counts_row(s, (('19', 'countries'), ('12', 'of 50 states'), ('1', 'city')), live=1)
    text(s, 'And which states?', 201, 372, align='center', **HEAD); y = 392
    for r in TILES:
        for i, t in enumerate(r.split()):
            if t == '.': continue
            xx = X + i * (Z + G_); on = t in TWELVE; s.c.drawPath(rrect(xx, y, Z, Z, 11), paint(NA if on else TILE)); cx = xx + Z / 2
            if t == 'IL': icon(s, 'house', cx, y + 11.8, 13.5, INK, weight='fill')
            elif on: check(s, cx, y + 12, 4.4, INK, 2.6)
            text(s, t, cx, y + (36 if on else 28.6), size=18, align='center', color=INK if on else T.WHITE, tracking_em=.0, **BIG)
        y += Z + G_
    s.changed(); print('tiles end', y - G_)
    bottom(s, 'Skip', 'Done', arrow=False, lw=96, top=782); finish(s, '04-us-states.png')


if __name__ == '__main__': main()
