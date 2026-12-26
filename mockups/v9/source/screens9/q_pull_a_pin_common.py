"""Pull a pin, v8: the lit globe under the whole flow. Import with *. Run every script as  flock /tmp/globe.lock python3 screens/q_pull_a_pin_N.py"""
import q_air                                                 # more air after a figure that ends in 1
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
import q_globe as G; from kit.canvas import radial
from y_pull_a_pin_common import *
from q_globe import *
from q_map_tab_common import fair, one_glass, tokyo
from q_sticker_toast import sticker_toast
from q_map_tab_common import seat, near_chrome
OUT = '/mnt/project-files/mockups/v9/pull-a-pin/'; SCRATCH = '/home/user/v2/out/v9/pull-a-pin/'
LANDED = dict(cx=603, cy=1400, radius=940, lat0=-15, lon0=137, roll_deg=0)            # exactly the camera of map-tab/05
CROSSING = dict(cx=603, cy=1384, radius=740, lat0=15, lon0=-171, roll_deg=0)          # half way there: turned west over the Pacific, a third larger than at rest
# the tap route: Sydney dead centre (201, 437), and the ball's lit edge in sight at the top (y 138), as on every close-up of the Map; so close that Antarctica stays below the screen
_R = 2620; CLOSE = dict(cx=603, cy=414 + _R, radius=_R, lat0=SYDNEY[0] - float(np.degrees(np.arcsin(1 - (1311 - 414) / _R))), lon0=SYDNEY[1], roll_deg=0)
G0 = np.array([11, 12, 14], np.float32)


def globe(cam, *extra):
    """(globe, picture as seen on GROUND, float) for a camera; extra=('AUS',) fills it too. Kept in this flow's own folder."""
    key = hashlib.sha1(repr((G.VERSION, 'v9 lit sky', sorted(cam.items()), extra)).encode()).hexdigest()[:12]; f = f'{SCRATCH}{key}.npy'; g = Globe(1206, 2622, **cam)
    if os.path.exists(f): a = np.load(f)
    else: os.makedirs(SCRATCH, exist_ok=True); _, a = picture(cam, VISITED + extra); np.save(f, a)
    return g, G.seen(a)


def on(img, g):
    s = Screen(); s.blit(np.clip(img + .5, 0, 255).astype(np.uint8), 0, 0); s.globe = g; s.changed(); return s


def hint(s, words, x, y, align='left', strong=True, style='body', color=WHITE):
    """As in y_pull_a_pin_common; a centred line is centred on its ink."""
    a, b = text_ink(words, style, strong); x0 = {'left': x, 'center': x - (b - a) / 2, 'right': x - (b - a)}[align] - a; st = dict(TYPE[style]); st.update(dict(width='semiexpanded', weight='bold', tracking_em=-.006) if strong else {})
    for al, r in ((.42, 9), (.50, 2.2)):
        s.c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.DropShadowOnly(0, 1, r, r, skia.ColorSetARGB(int(al * 255), 6, 10, 18)))); text(s, words, x0, y, color=color, optical=False, **st); s.c.restore()
    text(s, words, x0, y, color=color, optical=False, **st); s.changed(); return b - a


def place_title(s, name, line, color=PINK):
    """What the pin is over, centred where the counts were: the kit's screen title and quiet line, 97 and 120."""
    put(s, name, 201, 97, 'title', align='center'); put(s, line, 201, 120, 'caption', color, 'center')


def dimmed(img, k): return G.stepped(img, min(1., (1 - k) * 2.5))      # one step back into the evening, never toward black


def ground_shadow(s, x, y, w=20, a=.55, touch=True):
    """What a pin held in the air leaves on the ground: a small dark contact spot where it would land, a wide soft one leaning away from the lamp."""
    c = s.c; c.save(); c.translate(x, y); c.rotate(24); c.drawOval(skia.Rect.MakeLTRB(-w * .30, -w * .26, w * 1.25, w * .34), paint(0xFF020812, a * .75, blur=w * .20)); c.restore()
    c.drawOval(skia.Rect.MakeLTRB(x - w * .34, y - w * .13, x + w * .40, y + w * .17), paint(0xFF020812, a, blur=w * .085))
    s.changed()


def pin(s, x, y, h=30, plus=False, alpha=1., tilt=0., ground=None, shade=True, air=False):
    """The app's own teardrop (q_globe's outline), larger, lit from the upper left like the globe. x, y is the tip.
    ground=(gx, gy): it is held in the air and its shadow lies there. ground=None: it stands, with the marker's own contact shadow."""
    c = s.c; r = h / 3.28; hy = -r * 2.28; body = G._tear(0, 0, r); rim = G._tear(0, 0, r, 2.28, max(.5, r * .042))
    if alpha < 1: c.saveLayer(None, skia.Paint(Alphaf=alpha))
    if air: pass                                             # in the air with no ball below it: no shadow on the empty space
    elif ground is not None: ground_shadow(s, *ground, w=r * 1.5)
    elif alpha == 1: ground_shadow(s, x, y, w=r * 1.05, a=.62)
    c.save(); c.translate(x, y); c.rotate(tilt)
    if ground is not None or air: c.save(); c.translate(r * .18, r * .42); c.drawPath(body, paint(0xFF020812, .34, blur=r * .38)); c.restore()
    else: c.save(); c.translate(r * .10, r * .16); c.drawPath(body, paint(0xFF020812, .34, blur=r * .20)); c.restore()
    c.drawPath(rim, paint(0xFF14161B, .92)); c.drawPath(body, paint(WHITE))
    if shade and h >= 30:                                    # one lamp: white on the upper left, a breath of blue grey where the head turns away
        c.save(); c.clipPath(body, True); c.drawPath(body, paint(shader=radial(-r * .42, hy - r * .50, r * 3.3, [0xFFFFFFFF, 0xFFFFFFFF, 0xFFDDE4EF, 0xFFA9B6CA], [0, .36, .66, 1]))); c.restore()
    if plus:
        a = r * .42; l = paint(0xFF14161B, stroke=max(1.6, r * .16)); c.drawLine(-a, hy, a, hy, l); c.drawLine(0, hy - a, 0, hy + a, l)
    else: c.drawCircle(0, hy, r * .40, paint(0xFF14161B))
    c.restore()
    if alpha < 1: c.restore()
    s.changed()


def head_y(y, h): return y - h / 3.28 * 2.28                 # where the head of a pin of height h is centred


def sphere_ring(img, g, d, r, lead=.35, tail=2.2, a=.9, col=(255, 255, 255)):
    """A wave on the ball r degrees out: a crisp front edge, a long soft tail behind it. Lit a little less on the far side."""
    x = d - r; k = np.where(x > 0, np.exp(-(x / lead) ** 2), np.exp(-(np.abs(x) / tail) ** 1.15)) * a * (d < 179); return img + (np.float32(col) - img) * k[..., None]


def landed(cam=LANDED, h=30):
    """Sydney has landed, as in map-tab/05: the same picture, pins and name, before the counts and the message."""
    g, img = globe(cam, 'AUS'); s = on(img, g); tokyo(s); x, y, _ = at(s, *SYDNEY)
    put(s, 'Sydney', x - 13, y - 12, 'caption', INK, 'right', strong=True); marker(s, x, y, h); return s


def news(s):
    """The four things that say it is saved: counts, message, dot, and the pin itself. The same in 3 and 4. A new country, so the message shows its sticker."""
    counts_row(s, (20, 23, 165), colors=(PINK, WHITE, PINK)); wheel_button(s); sticker_toast(s, 'australia', 'Sydney added', 'Australia sticker is waiting', ('Add date', 'Undo')); chrome(s, 0, dot=2, dot_color=PINK)


EDGE = np.float32([255, 138, 194])                           # Oceania's pink, a little lit: the edge that says "this one"


def shore(m, soft=3.2):
    """Distance in px from a country's coast (+ inside), the coast smoothed like a cut edge: small bays and islets do not tie knots in the line."""
    q = ndi.gaussian_filter(m.astype(np.float32), soft) > .5; lab, n = ndi.label(q); big = np.bincount(lab.ravel()); big[0] = 0; q = (big > 1100)[lab]      # islets stay plain land: ringed, they would be pink blobs
    return ndi.gaussian_filter(np.where(q, ndi.distance_transform_edt(q) - .5, .5 - ndi.distance_transform_edt(~q)).astype(np.float32), 1.)


light = lambda f, k, col=LIFT: 255 - (255 - f) * (1 - np.float32(col) / 255 * k[..., None])      # light adds, it does not paint


def edged(img, d, w, reach=1.):
    """The bright pink edge, w px wide, of a country you are about to add: a glow outside it, a narrower one inside. d = shore()."""
    out = np.clip(-d, 0, None); img = light(img, (np.exp(-(out / (30 * reach)) ** 1.2) * .40 + np.exp(-out / (8 * reach)) * .42) * (d < 0)); img = light(img, np.exp(-np.clip(d, 0, None) / (8 * reach)) * (d >= 0) * .45)
    return img + (EDGE - img) * np.clip(w / 2 - np.abs(d) + .5, 0, 1)[..., None]


def offered(rest, m, line=None, dim=.80, w=7.2):
    """The country under the pin, not yet yours: the ball steps back, this land alone stays lit. It keeps the slate of land not visited, because the pink is earned when you
    let go; until then only its outline is pink, bright, with a glow outside it and a narrow one inside."""
    img = dimmed(rest, dim); return edged(img + (rest * 1.10 - img) * m[..., None], shore(m), w)


from y_pull_a_pin_common import scrim                       # u_kit's star import brings another function of this name
