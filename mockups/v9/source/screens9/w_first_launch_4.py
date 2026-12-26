"""First launch 4 (v7), the fifty states and DC: a tile map under the real map.  python3 w_first_launch_4.py"""
from w_first_launch_common import *

# Eight wide. Every neighbour a person would look for is beside, above or below. DC sits under MD and DE, beside VA's side of the coast.
TILES = ['AK . . . . VT NH ME', 'WA MT ND MN WI MI NY MA', 'OR ID SD IA IL IN CT RI', 'NV WY NE MO KY OH PA NJ', 'CA UT CO KS TN WV MD DE', '. AZ NM OK AR VA NC DC', '. . TX LA MS AL GA SC', 'HI . . . . . FL .']
TWELVE = 'IL WI MI IN OH NY FL TX CA AZ UT CO'.split()
CAMERA = dict(cx=603, cy=1845, radius=1455, lat0=-10, lon0=-96.5, roll_deg=0)
Z, PX, PY, Y = 42, (CONTENT_W - 42) / 7, 46.6, 409       # tiles 42, a step of 47: every touch area is 44 or more


def main():
    from scenes.globe4b import _state_rings
    flat = [t for r in TILES for t in r.split() if t != '.']; assert len(flat) == len(set(flat)) == 51, len(flat)
    s = Screen(); g, px = globe(CAMERA, ('USA',), TWELVE); show(s, px); edge(s, g)
    p = skia.Path()                                      # the one just ticked: the same colour as the others, a thicker edge, its name above it
    for poly in _state_rings('CO'):
        for r in poly: p.addPoly([skia.Point(*(float(v) / 3 for v in g.project(la, lo)[:2])) for lo, la in r], True)
    s.c.drawPath(p, paint(T.BLACK, .35, stroke=4.4, blur=1.6)); s.c.drawPath(p, paint(WHITE, stroke=2.4)); s.changed(); b = p.getBounds()
    halo_text(s, 'Colorado', b.centerX(), b.top() - 10, 17, 'center', width='semiexpanded', weight='bold'); s.changed()
    sink(s, 306, 348); cover(s, 347.6, 874); tally(s, 19, 12, 1, live=1); back(s)
    put(s, 'And which states?', MARGIN, 374, 'headline'); put(s, 'Tap any you’ve been to, or finish', MARGIN, 395, 'caption', TEXT_2); put(s, '2 of 2', RIGHT, 374, 'caption', TEXT_2, 'right')
    y = Y
    for r in TILES:
        for i, t in enumerate(r.split()):
            if t == '.': continue
            x = MARGIN + i * PX; on = t in TWELVE; box = rrect(x, y, Z, Z, RADIUS.tile)
            s.c.drawPath(box, paint(COL['NA'] if on else TILE)); s.changed()
            put(s, t, x + Z / 2, y + 28.4, 'caption', INK if on else WHITE, 'center', strong=True)
            if t == 'IL': icon(s, 'house', x + Z - 9.5, y + 9, 11.5, INK, weight='fill')
            elif on: check(s, x + Z - 9.5, y + 8.8, 3.1, INK, 2.)
        y += PY
    x = MARGIN + PX; w = 4 * PX + Z; yy = y - PY + Z / 2; tw = wide('Show as a list', 'caption', True); x += (w - tw - 58) / 2; glass(s, x, yy - 22, tw + 58, 44)      # in the empty Gulf: full names for anyone who does not know the letters
    icon(s, 'list-bullets', x + 26, yy, 18, WHITE, weight='bold'); put(s, 'Show as a list', x + 42, yy + 5.4, 'caption', strong=True)
    s.changed(); print('tiles end', y - PY + Z); foot(s, 'Done', melt=None); done(s, '04-us-states.png')


if __name__ == '__main__': main()
