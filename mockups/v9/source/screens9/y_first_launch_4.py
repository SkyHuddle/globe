"""First launch 4, the fifty states and DC as tiles; 4b, the same as a list with full names. The way between them sits in the button row.  [b]"""
from y_first_launch_common import *

# Eight wide. Every neighbour a person would look for is beside, above or below. DC sits under MD and DE, beside VA's side of the coast.
TILES = ['AK . . . . VT NH ME', 'WA MT ND MN WI MI NY MA', 'OR ID SD IA IL IN CT RI', 'NV WY NE MO KY OH PA NJ', 'CA UT CO KS TN WV MD DE', '. AZ NM OK AR VA NC DC', '. . TX LA MS AL GA SC', 'HI . . . . . FL .']
TWELVE = 'IL WI MI IN OH NY FL TX CA AZ UT CO'.split()
CAMERA = dict(cx=603, cy=1845, radius=1455, lat0=-10, lon0=-96.5, roll_deg=0)
Z, PX, PY, Y = 42, (CONTENT_W - 42) / 7, 46.6, 409       # tiles 42, a step of 47: every touch area is 44 or more


NAMES = dict(AL='Alabama', AK='Alaska', AZ='Arizona', AR='Arkansas', CA='California', CO='Colorado', CT='Connecticut', DE='Delaware', FL='Florida', GA='Georgia', HI='Hawaii', ID='Idaho', IL='Illinois',
             IN='Indiana', IA='Iowa', KS='Kansas', KY='Kentucky', LA='Louisiana', ME='Maine', MD='Maryland', MA='Massachusetts', MI='Michigan', MN='Minnesota', MS='Mississippi', MO='Missouri', MT='Montana',
             NE='Nebraska', NV='Nevada', NH='New Hampshire', NJ='New Jersey', NM='New Mexico', NY='New York', NC='North Carolina', ND='North Dakota', OH='Ohio', OK='Oklahoma', OR='Oregon', PA='Pennsylvania',
             RI='Rhode Island', SC='South Carolina', SD='South Dakota', TN='Tennessee', TX='Texas', UT='Utah', VT='Vermont', VA='Virginia', WA='Washington', DC='Washington, DC', WV='West Virginia', WI='Wisconsin', WY='Wyoming')
CODE = {v: k for k, v in NAMES.items()}; ORDER = sorted(CODE); assert len(ORDER) == 51


def main(which='a'):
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
    if which == 'b':
        top = 409; names = ORDER; y = top - names.index('Tennessee') * LINE; a = s.snapshot()[:int((top - 6) * 3), :, :3].copy()
        for t in names:
            if top - LINE < y < 800: pick_row(s, y, t, COL['NA'], CODE.get(t) in TWELVE, note='Not counted as a state' if t == 'Washington, DC' else None)
            y += LINE
        s.blit(a, 0, 0); s.changed(); cover(s, top - 7, top - 5); sink(s, top - 5.4, top, up=True); sink(s, 752, 776); cover(s, 775.6, 874)
        list_foot(s, 'Show as tiles'); done(s, '04b-states-as-a-list.png'); return
    y = Y
    for r in TILES:
        for i, t in enumerate(r.split()):
            if t == '.': continue
            x = MARGIN + i * PX; on = t in TWELVE; box = rrect(x, y, Z, Z, RADIUS.tile)
            s.c.drawPath(box, paint(COL['NA'] if on else TILE)); s.changed()
            put(s, t, x + Z / 2, y + 28.4, 'caption', INK if on else WHITE, 'center', strong=True)
            if t == 'IL': icon(s, 'house', x + Z - 10, y + 9.4, 11.5, INK, weight='fill')
            elif on: check(s, x + Z - 10, y + 9.2, 3.1, INK, 2.)
        y += PY
    s.changed(); print('tiles end', y - PY + Z); list_foot(s, 'Show as a list'); done(s, '04-us-states.png')


if __name__ == '__main__': main(*sys.argv[1:])
