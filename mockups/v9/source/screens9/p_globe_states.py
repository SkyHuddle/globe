"""PROPOSAL, copy of q_first_launch_4.py: land that has stepped back fades toward navy, not black. Add the word lit for the proposed globe.

First launch 4, the fifty states and DC as tiles; 4b, the same as a list with full names. The way between them sits in the button row.  [b]"""
import sys; sys.dont_write_bytecode = True
LIT = 'lit' in sys.argv
if LIT: import p_globe_use
from q_first_launch_common import *
import q_globe as _G; _G.CACHE = '/tmp/globe/cache/'
NAVY, BACK = np.float32([34, 40, 104]), .62                    # the one recipe: this much of the way to this navy


def step_back(a, m, k=BACK, navy=NAVY):
    """Coloured land that is not the subject. It goes toward navy, so coral becomes plum, as in Places (03), never brick. a: H x W x 3, 0..255. m: where, 0..1."""
    return a + (navy - a) * (k * m)[..., None]


# Eight wide. Every neighbour a person would look for is beside, above or below. DC sits under MD and DE, beside VA's side of the coast.
TILES = ['AK . . . . VT NH ME', 'WA MT ND MN WI MI NY MA', 'OR ID SD IA IL IN CT RI', 'NV WY NE MO KY OH PA NJ', 'CA UT CO KS TN WV MD DE', '. AZ NM OK AR VA NC DC', '. . TX LA MS AL GA SC', 'HI . . . . . FL .']
TWELVE = 'IL WI MI IN OH NY FL TX CA AZ UT CO'.split()
CAM = dict(cx=603, cy=1845, radius=1455, lat0=-10, lon0=-96.5, roll_deg=0)
Z, Y = 118 / 3, 409; PX = lambda i: round(i * (CONTENT_W * 3 - 118) / 7) / 3; PY = 142 / 3      # tiles 39 1/3, 8 apart both ways, on whole pixels: a step of 47 1/3, so every touch area is 44 or more


NAMES = dict(AL='Alabama', AK='Alaska', AZ='Arizona', AR='Arkansas', CA='California', CO='Colorado', CT='Connecticut', DE='Delaware', FL='Florida', GA='Georgia', HI='Hawaii', ID='Idaho', IL='Illinois',
             IN='Indiana', IA='Iowa', KS='Kansas', KY='Kentucky', LA='Louisiana', ME='Maine', MD='Maryland', MA='Massachusetts', MI='Michigan', MN='Minnesota', MS='Mississippi', MO='Missouri', MT='Montana',
             NE='Nebraska', NV='Nevada', NH='New Hampshire', NJ='New Jersey', NM='New Mexico', NY='New York', NC='North Carolina', ND='North Dakota', OH='Ohio', OK='Oklahoma', OR='Oregon', PA='Pennsylvania',
             RI='Rhode Island', SC='South Carolina', SD='South Dakota', TN='Tennessee', TX='Texas', UT='Utah', VT='Vermont', VA='Virginia', WA='Washington', DC='Washington, DC', WV='West Virginia', WI='Wisconsin', WY='Wyoming')
CODE = {v: k for k, v in NAMES.items()}; ORDER = sorted(CODE); assert len(ORDER) == 51


def main(which='a'):
    from scenes.globe4b import _state_rings
    flat = [t for r in TILES for t in r.split() if t != '.']; assert len(flat) == len(set(flat)) == 51, len(flat)
    s = Screen(); g, px = globe(CAM, VISITED, TWELVE); show(s, px)
    far = np.zeros((2622, 1206), np.float32)              # every country ticked a step ago keeps its colour; it only steps back, so that the states lead
    for i in VISITED:
        if i != 'USA': far = np.maximum(far, mask(g, i))
    usa = mask(g, 'USA'); far = np.clip(ndi.gaussian_filter(far, 1.6) * 1.8, 0, 1) * (1 - np.clip(ndi.gaussian_filter(usa, 1.6) * 1.8, 0, 1)); a = s.snapshot()[..., :3].astype(np.float32)
    near_us = np.clip(ndi.gaussian_filter(usa, 1.6) * 1.8, 0, 1); shreds = np.clip((a[..., 0] - a[..., 2]) / 50, 0, 1) * (1 - near_us) * (ndi.uniform_filter(usa, 25) < .02); far = np.maximum(far, shreds)      # islets smaller than a mask pixel go with their country
    s.blit((step_back(a, far) + .5).astype(np.uint8), 0, 0); s.changed()
    p = skia.Path()                                      # the one just ticked: the same colour as the others, a thicker edge, its name above it
    for poly in _state_rings('CO'):
        for r in poly: p.addPoly([skia.Point(*(float(v) / 3 for v in g.project(la, lo)[:2])) for lo, la in r], True)
    s.c.save(); s.c.clipPath(p, skia.ClipOp.kDifference, True); s.c.drawPath(p, paint(T.BLACK, .35, stroke=4.4, blur=1.6)); s.c.restore(); s.changed()      # its shade falls outside only
    land(s, g, mask(g, 'CO', True), NA, lift=.16, glow=.25, hills=(.98, 1.05)); s.c.drawPath(p, paint(WHITE, stroke=2.4)); s.changed(); b = p.getBounds()
    halo_text(s, 'Colorado', b.centerX(), b.top() - 10, 17, 'center', width='semiexpanded', weight='bold'); s.changed()
    sink(s, 306, 348); cover(s, 347.6, 874); tally(s, 19, 12, 1, live=1, col=NA); back(s)
    put(s, 'And which states?', MARGIN, 374, 'headline'); put(s, 'Tap any you’ve been to, or finish', MARGIN, 397, 'caption', TEXT_2); put(s, '2 of 2', RIGHT, 374, 'caption', TEXT_2, 'right')
    if which == 'b':
        top = 409; names = ORDER; y = top - names.index('Tennessee') * LINE; a = s.snapshot()[:int((top - 6) * 3), :, :3].copy()
        for t in names:
            if top - LINE < y < 800: pick_row(s, y, t, COL['NA'], CODE.get(t) in TWELVE, note='Not counted as a state' if t == 'Washington, DC' else None)
            y += LINE
        s.blit(a, 0, 0); s.changed(); cover(s, top - 7, top - 5); sink(s, top - 5.4, top, up=True); sink(s, 752, 772); cover(s, 771.6, 874)
        list_foot(s, 'Show as tiles'); raise SystemExit; return
    y = Y
    for r in TILES:
        for i, t in enumerate(r.split()):
            if t == '.': continue
            x = MARGIN + PX(i); on = t in TWELVE; box = rrect(x, y, Z, Z, RADIUS.tile)
            s.c.drawPath(box, paint(COL['NA'] if on else TILE)); s.changed()
            put(s, t, x + Z / 2, y + Z / 2 + 5.4, 'caption', INK if on else WHITE, 'center', strong=True)
            if t == 'IL': icon(s, 'house', x + Z - 8.6, y + 8.2, 10.5, INK, weight='fill')
            elif on: check(s, x + Z - 8.2, y + 7.4, 2.7, INK, 1.8)
        y += PY
    s.changed(); print('tiles end', y - PY + Z); list_foot(s, 'Show as a list'); nav.report(); save(s, [v for v in sys.argv if v.endswith('.png')][0])


if __name__ == '__main__': main()
