"""v7 (copied from t_pull_a_pin_common.py, now on u_kit). Shared by the eight Pull a pin screens: cached globes, the turned-to-Australia ground, the spread, pins, hints, finger."""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
from t_common import *; from b_common import _rings, _vec
import hashlib, json
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from kit.text import measure
from screens.r2_04_zoom_country import pin_big
from screens.r4_05_new_before import SYDNEY
from x_shared import *

OUT = '/mnt/project-files/mockups/v7/pull-a-pin/'; SCRATCH = '/home/user/v2/out/v7/pull-a-pin/'
VISITED = [k for k, *_ in COUNTRIES]; HOME = ADD_C                  # (355, 822), where the plus lives
AUS_CAMERA = dict(cx=603, cy=1420, radius=1004, lat0=-14, lon0=138, roll_deg=0)      # turned so Australia AND New Zealand clear the tallest message (its top is y 679)
ZOOM = dict(cx=603, cy=1311, radius=1640, lat0=SYDNEY[0], lon0=SYDNEY[1], roll_deg=0)  # Sydney dead centre; one step further out than before, where the globe picture still has detail
LIFT = np.array([255, 122, 184], np.float32); PALE = np.array([255, 226, 240], np.float32)


def aus(extra=(), cam=None, tag='aus9-'):
    """(globe, pixels) of the globe turned to Australia; extra=('AUS',) fills it."""
    g = Globe(1206, 2622, **(cam or AUS_CAMERA)); f = SCRATCH + tag + ''.join(extra) + '.npy'
    if os.path.exists(f): return g, np.load(f)
    a = g.render(VISITED + list(extra), STATES); np.save(f, a); return g, a


def masks(g, iso='AUS', line=2.6):
    """Full-screen coverage of a country and of its outline (specks of islands get no outline)."""
    x0, y0, x1, y1 = g._ground()['box']; m = np.zeros((2622, 1206), np.float32); e = m.copy(); m[y0:y1, x0:x1] = g._cover(g._path(_rings(iso)))
    e[y0:y1, x0:x1] = g._cover(g._path([p for p in _rings(iso) if len(p[0]) > 60]), line); return m, e


def arc(g, lat, lon):
    """Angle in degrees on the sphere from a place, for every pixel; rings drawn from it lie on the globe."""
    yy, xx = np.mgrid[0:2622, 0:1206].astype(np.float32); X, Y = (xx + .5 - g.cx) / g.R, -(yy + .5 - g.cy) / g.R; q = X * X + Y * Y; Z = np.sqrt(np.clip(1 - q, 0, 1))
    v = _vec(np.array([lat]), np.array([lon]))[0]; d = np.degrees(np.arccos(np.clip(X * (v @ g.r) + Y * (v @ g.u) + Z * (v @ g.f), -1, 1))); d[q > 1] = 180; return d


def travel(m, ox, oy, q=5):
    """How far the colour has to run over land from the pin, in px. It runs a little faster along the shore and over low ground."""
    f = SCRATCH + 'travel9.npy'
    if os.path.exists(f): return np.load(f)
    h, w = 2622 // q, 1206 // q; M = m[:h * q, :w * q].reshape(h, q, w, q).mean((1, 3)) > .4; idx = -np.ones((h, w), int); idx[M] = np.arange(M.sum())
    inland = ndi.distance_transform_edt(M) * q; rng = np.random.default_rng(4); n = ndi.gaussian_filter(rng.standard_normal((h, w)), 13); n /= n.std()
    slow = (1 + .30 * np.clip(inland / 110, 0, 1)) * np.exp(.30 * n); I, J, C = [], [], []
    for dy, dx in ((0, 1), (1, 0), (1, 1), (1, -1), (1, 2), (2, 1), (1, -2), (2, -1)):
        a = idx[max(0, -dy):h - max(0, dy), max(0, -dx):w - max(0, dx)]; b = idx[max(0, dy):, max(0, dx):w + min(0, dx)][:a.shape[0], :a.shape[1]]
        sa = slow[max(0, -dy):h - max(0, dy), max(0, -dx):w - max(0, dx)]; ok = (a >= 0) & (b >= 0); I.append(a[ok]); J.append(b[ok]); C.append(np.hypot(dx, dy) * q * sa[ok])
    N = int(M.sum()); G = coo_matrix((np.concatenate(C), (np.concatenate(I), np.concatenate(J))), (N, N)).tocsr()
    ys, xs = np.nonzero(M); s0 = np.argmin((ys * q - oy) ** 2 + (xs * q - ox) ** 2); D = dijkstra(G, directed=False, indices=s0)
    far = np.isinf(D); D[far] = np.hypot(ys[far] * q - oy, xs[far] * q - ox) * 1.35                                      # Tasmania: over the water
    T_ = np.zeros((h, w)); T_[M] = D; i = ndi.distance_transform_edt(~M, return_distances=False, return_indices=True); T_ = T_[tuple(i)]; T_ = ndi.gaussian_filter(T_, 1.6)
    big = ndi.zoom(T_, q, order=1); out = np.full((2622, 1206), 9e3, np.float32); out[:big.shape[0], :big.shape[1]] = big; np.save(f, out); return out


def screen(a, g):
    s = Screen(); s.blit(np.clip(a + .5, 0, 255).astype(np.uint8), 0, 0); s.globe = g; space(s); return s


def tokyo(s):
    x, y, _ = at(s, 35.68, 139.69); marker(s, x, y); s.changed()


def finger(s, x, y, r=27):
    """Only for the picture: where the finger is."""
    s.c.drawCircle(x, y, r, paint(T.WHITE, .26)); s.c.drawCircle(x, y, r, paint(T.WHITE, .72, stroke=1.5)); s.changed()


def ring(img, d, r, w, a, col=(255, 255, 255)):
    """A soft ring r degrees out on the sphere, w degrees wide, strength a."""
    k = (np.exp(-((d - r) / w) ** 2) * a)[..., None]; return img + (np.array(col, np.float32) - img) * k


def pin(s, x, y, h=30, plus=False, alpha=1., tilt=0.):
    """The map's own marker, larger: outline grows by the square root of the size, so a big pin does not get a heavy rim."""
    c = s.c; r = h / 3.05; w = 1.15 * (h / 19) ** .5; hy = -r * 2.05; p = skia.Path(); p.addCircle(0, hy, r); q = skia.Path(); q.moveTo(-r * .74, hy + r * .67)
    q.quadTo(-r * .2, -r * .5, 0, 0); q.quadTo(r * .2, -r * .5, r * .74, hy + r * .67); q.close(); p = skia.Op(p, q, skia.kUnion_PathOp)
    if alpha < 1: c.saveLayer(None, skia.Paint(Alphaf=alpha))
    c.save(); c.translate(x, y); c.rotate(tilt); 
    if h < 40: c.drawOval(skia.Rect.MakeXYWH(-h * .30, -h * .52, h * .74, h * .58), paint(T.BLACK, .32, blur=2.4))
    else: c.save(); c.translate(3, 8); c.drawPath(p, paint(T.BLACK, .36, blur=8)); c.restore()                    # carried in the air: its own shape, lower and softer
   
    c.drawPath(p, paint(0xFF15120B, stroke=w * 2)); c.drawPath(p, paint(WHITE))
    if plus:
        a = r * .42; l = paint(INK, stroke=max(1.6, r * .16)); c.drawLine(-a, hy, a, hy, l); c.drawLine(0, hy - a, 0, hy + a, l)
    else: c.drawCircle(0, hy, r * .40, paint(0xFF15120B))
    c.restore()
    if alpha < 1: c.restore()
    s.changed()


def hint(s, words, x, y, align='left', strong=True, style='body', color=WHITE):
    """A hint is only words (kit rule 15). A soft dark breath under them, the shape of the words, keeps them readable over the globe."""
    w = wide(words, style, strong); x0 = {'left': x, 'center': x - w / 2, 'right': x - w}[align]
    for a, r in ((.42, 9), (.50, 2.2)):
        s.c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.DropShadowOnly(0, 1, r, r, skia.ColorSetARGB(int(a * 255), 6, 10, 18)))); put(s, words, x0, y, style, color, strong=strong); s.c.restore()
    put(s, words, x0, y, style, color, strong=strong); return w


def empty_home(s):
    """Where the plus was: a soft empty ring, nothing in it."""
    x, y = HOME; c = s.c; c.drawCircle(x, y, 30, paint(T.BLACK, .22)); c.drawCircle(x, y, 30, paint(WHITE, .20, stroke=5, blur=2)); c.drawCircle(x, y, 30, paint(WHITE, .55, stroke=1.4)); s.changed()


def place_title(s, name, line, color=PINK):
    """What the pin is over, centred where the counts were (they are centred too)."""
    put(s, name, 201, 95, 'title', align='center'); put(s, line, 201, 120, 'body', color, 'center')


def country_glow(rest, m, line, dim=.62, tint=.30):
    """The country under the pin: the only undimmed land, a light tint, a bright outline. Full colour is kept for the landing."""
    f = rest.astype(np.float32); img = f * dim; halo = np.clip(ndi.gaussian_filter(m, 13) * 1.4, 0, 1) * (1 - m); img += (LIFT - img) * (halo * .42)[..., None]
    lum = f.mean(-1, keepdims=True) / 140; tinted = f + (np.clip(LIFT * (.72 + .30 * lum), 0, 255) - f) * tint; img += (tinted - img) * m[..., None]
    e = np.clip(ndi.gaussian_filter(line, .7) * 1.25, 0, 1); return img + (np.array([255, 190, 221], np.float32) - img) * e[..., None]


def scrim(s, y0, y1, a=1., up=False):
    """GROUND, full on one side of the band y0..y1 and gone on the other. up=True: solid above y0. Otherwise solid below y1."""
    st = [0, .25, .5, .75, 1]; al = [a, a * .84, a * .5, a * .16, 0] if up else [0, a * .16, a * .5, a * .84, a]; r = skia.Rect.MakeLTRB
    s.c.drawRect(r(0, 0, 402, y1) if up else r(0, y0, 402, 874), paint(shader=linear(0, y0, 0, y1, [T.rgba(GROUND, v) for v in al], st))); s.changed()


def cancel_target(s):
    """While the pin is held, the plus's corner is where you drop it to stop: the same Cancel button as on the tap route, one word, no x."""
    quiet_button(s, 'Cancel', RIGHT - 112, HOME[1] - 25, 112)


def home_pins(without=()):
    """The very pins of map-tab/01, chosen and seated by the Map tab's own functions, so the pictures agree pixel for pixel."""
    from y_map_tab_common import seat, spaced; return seat(spaced() - set(without))


def map_pins(s, message_top):
    """The Map's own pins, leaving out any that the message would cut in half or cover."""
    import b_common; hidden = {c['name'] for c in cities() if s.globe.project(c['lat'], c['lon'])[1] / 3 > message_top - 4}
    print('   under the message:', sorted(home_pins() & hidden)); home_pins(hidden); bare = s.snapshot()[..., :3].copy()
    b_common._markers(s, 'pins'); mine = s.snapshot()[..., :3].copy()                                   # pins over this screen's own rings
    clean = globe_screen(counts=None, markers=None).snapshot()[..., :3]; home_ = globe_screen(counts=None).snapshot()[..., :3]     # away from the rings: the Map tab's very pixels
    s.blit(np.where((bare == clean).all(-1, keepdims=True), home_, mine).astype(np.uint8)); s.changed()


def fade_globe(s, y0=686, y1=776):
    """Under the tall message the globe goes down into the dark, so no strip of Antarctica is left between the message and the bar."""
    scrim(s, y0, y1); s.c.drawRect(skia.Rect.MakeLTRB(0, y1, 402, 874), paint(GROUND)); s.changed()
