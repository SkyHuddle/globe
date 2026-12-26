"""First launch, v8: y_first_launch_common on the new lit globe. Holds what this flow adds: the colour that lands, and the sticker that pops out of a ticked tile."""
import q_air                                                 # more air after a figure that ends in 1
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
from passport import util as _U                           # Algeria is not one of the sample countries: tell the globe its number and its continent before it loads
_U.ISO['DZA'], _U.CONT['DZA'] = '012', 'AF'
import os
import q_globe as QG
import w_first_launch_common as W
from y_first_launch_common import *
from q_globe import *
import m_tiles as MT, y_places_common as YP
from scipy import ndimage as ndi
OUT = '/mnt/project-files/mockups/v9/first-launch/'; os.makedirs(OUT, exist_ok=True)
W.marker = QG.marker; cover = W.cover                    # the kit photo module has another cover()
BALL = dict(cx=603, cy=759, radius=345, roll_deg=0)      # the whole ball on the wall: y 138 to 368, the same on 3, 3b and 7


import y_first_launch_common as YF, x_shared as XS
SIDE = YF.SIDE = W.SIDE = 8; LINE = 52                   # one gap between names everywhere: 8 across, 8 down (a name is 44 high, so a step is 52)
def ask(s, words, step, y=ASK_Y, sub='Often visited from the US'):
    """As in w_first_launch_common, with the kit's step: the quiet line 23 under the title."""
    if sub: put(s, sub, MARGIN, y + 23, 'caption', TEXT_2)
    put(s, words, MARGIN, y, 'headline'); put(s, step, RIGHT, y, 'caption', TEXT_2, 'right')


def foot(s, label, icon_name=None, melt=(772, 789)):
    """Search at the left, the way on at the right, 8 between them. The last row has melted away 8 above them."""
    if melt: sink(s, *melt); cover(s, melt[1] - .4, 874)
    round_button(s, 'magnifying-glass', MARGIN + 22, FOOT + 25); primary_button(s, label, 68, FOOT, RIGHT - 68, icon_name=icon_name)


def keyboard(s, ret='search'): XS.keyboard(s, ret=ret)


def globe(camera, isos, states=()): return QG.picture(camera, tuple(isos), tuple(states))


def show(s, px): s.blit(px, 0, 0); space(s)


def pin(s, g, la, lo, h=18):
    x, y, *_ = g.project(la, lo); x, y = float(x) / 3, float(y) / 3; QG.marker(s, x, y, h); return x, y


def mask(g, iso, state=False):
    """Where a country lies on the picture, 0..1, whole canvas."""
    x0, y0, x1, y1 = g._ground()['box']; m = np.zeros((2622, 1206), np.float32); m[y0:y1, x0:x1] = g._cover(g._path((QG._state_rings if state else QG._rings)(iso))); g._g = None; return m


def land(s, g, iso, col, lift=.13, glow=.8, wide_=1., hills=(.80, 1.16)):
    """The country just ticked, a moment after its colour has landed: brighter than the rest, white at its edge, its own colour spilling on the sea."""
    m = (mask(g, iso) if isinstance(iso, str) else iso)[..., None]; a = s.snapshot()[..., :3].astype(np.float32); c = np.array([(col >> k) & 255 for k in (16, 8, 0)], np.float32); b = lambda r: ndi.gaussian_filter(m[..., 0], r * wide_)[..., None]
    yy, xx = np.mgrid[0:2622, 0:1206]; on = np.clip(g.R - np.hypot(xx - g.cx, yy - g.cy) + 1, 0, 1)[..., None]      # the glow stays on the ball
    g0 = (np.clip(b(9) * 1.5, 0, 1) * .55 + np.clip(b(26) * 1.5, 0, 1) * .45) * glow * (1 - m) * on; a = a + (255 - a) * (g0 * c / 255)
    q = a.mean(-1, keepdims=True); hill = np.clip(q / np.maximum((ndi.gaussian_filter(q[..., 0] * m[..., 0], 26) / np.maximum(ndi.gaussian_filter(m[..., 0], 26), 1e-3))[..., None], 1), *hills); full = np.clip(c * hill, 0, 255);      # full colour, its hills kept
    full = full + (255 - full) * lift; a = a * (1 - m) + full * m
    e = np.clip(ndi.gaussian_filter(np.abs(ndi.sobel(m[..., 0], 0)) + np.abs(ndi.sobel(m[..., 0], 1)), 1.) * .34, 0, 1)[..., None]; a = a + (255 - a) * e * .9
    s.blit(np.clip(a + .5, 0, 255).astype(np.uint8), 0, 0); s.changed()


def pop(s, key, cx, cy, size, turn=-8, tile_=None):
    """The sticker on its way up out of the tile just ticked: slightly turned, a tight shadow under it and a wide soft one lower down."""
    im, (x0, y0, x1, y1) = MT._vinyl(key); k = size / max(y1 - y0, x1 - x0); c = s.c
    def lay(dx, dy, z, p):
        c.save(); c.translate(cx + dx, cy + dy); c.rotate(turn); c.scale(k * z, k * z); c.translate(-(x0 + x1) / 2, -(y0 + y1) / 2); c.drawImage(im, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), p); c.restore()
    def shade(a, blur): return skia.Paint(AntiAlias=True, ColorFilter=skia.ColorFilters.Blend(T.rgba(0xFF02040A, a), skia.BlendMode.kSrcIn), ImageFilter=skia.ImageFilters.Blur(blur / k, blur / k))
    lay(5, 17, .97, shade(.46, 11)); lay(2, 5, 1, shade(.55, 3.2)); lay(0, 0, 1, skia.Paint(AntiAlias=True)); s.changed()


def tally(s, n, st, c, live=None, col=WHITE):
    """The kit's counts. While you tick, the one you are changing stays lit, for a moment in the colour of the country just ticked."""
    w = (('country', 'countries')[n != 1], ('state', 'states')[st != 1], ('city', 'cities')[c != 1])
    counts_row(s, (n, st, c), w, colors=[col if live == i else WHITE if live is None else DIM for i in range(3)])


def done(s, name): nav.report(); save(s, OUT + name)


# Aruba is a territory: it has its own line in Settings (settings/02-what-counts.png) and is not on the wall of countries; Croatia has its place
FIRST30 = [('Croatia', EU) if t[0] == 'Aruba' else t for t in FIRST30]
