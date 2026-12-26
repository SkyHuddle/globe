"""Concept: pull the plus out onto the globe; it becomes a pin, the country lights up, a loupe finds the city. Then let go.
python3 c_add_2.py [b]"""
from c_add_common import *; from c_add_common import _rings

OSAKA = (34.69, 135.50)
CAMERA = dict(cx=540, cy=1950, radius=1500, lat0=25, lon0=128, roll_deg=0)
BASE = [k for k, *_ in COUNTRIES if k != 'JPN']
ZOOM = 13.0; LR = 101; LC = (118, 404)            # loupe: magnification, radius, centre in pt


def cover(path, width=None):
    a = np.zeros((2622, 1206), np.uint8); f = skia.Surface.MakeRasterDirect(skia.ImageInfo.MakeA8(1206, 2622), a, 1206); q = skia.Paint(AntiAlias=True)
    if width: q.setStyle(skia.Paint.kStroke_Style); q.setStrokeWidth(width); q.setStrokeJoin(skia.Paint.kRound_Join)
    f.getCanvas().drawPath(path, q); f.flushAndSubmit(); del f; return a.astype(np.float32) / 255


def japan(g):
    p = g._path(_rings('JPN')); x0, y0 = g._ground()['box'][:2]; p.offset(float(x0), float(y0)); return p


def lens(s):
    """The loupe: the same globe drawn again, ZOOM times closer, in a round glass."""
    D = LR * 2 * 3 + 6; cam = dict(CAMERA, cx=D / 2, cy=D / 2 + 60, radius=CAMERA['radius'] * ZOOM, lat0=OSAKA[0], lon0=OSAKA[1])
    g, px = globe(cam, BASE + ['JPN'], (), D, D); im = skia.Image.fromarray(np.dstack([px, np.full(px.shape[:2], 255, np.uint8)]).copy(), skia.ColorType.kRGBA_8888_ColorType)
    cx, cy = LC; c = s.c
    c.drawCircle(cx, cy + 6, LR + 4, paint(T.BLACK, .55, blur=12))
    c.save(); p = skia.Path(); p.addCircle(cx, cy, LR); c.clipPath(p, True)
    c.drawImageRect(im, skia.Rect.MakeXYWH(cx - D / 6, cy - D / 6, D / 3, D / 3), skia.SamplingOptions(skia.FilterMode.kLinear))
    P = lambda la, lo: tuple(v / 3 + o - D / 6 for v, o in zip(g.project(la, lo)[:2], (cx, cy)))
    for n, la, lo, dx, dy, al in (('Kyoto', 35.01, 135.77, 9, 0, 'left'), ('Nara', 34.68, 135.83, 9, 5, 'left'), ('Kobe', 34.69, 135.19, -7, -10, 'right')):
        x, y = P(la, lo); c.drawCircle(x, y, 4.6, paint(INK)); c.drawCircle(x, y, 3.1, paint(T.WHITE))
        text(s, n, x + dx, y + dy + 4, size=13, weight='semibold', color=INK, align=al)
    x, y = P(*OSAKA); c.restore()
    c.drawCircle(cx, cy, LR, paint(T.WHITE, stroke=4)); c.drawCircle(cx, cy, LR + 2.6, paint(INK, .8, stroke=1.2))
    s.changed(); return x, y


def main():
    s = Screen(); g, rest = globe(CAMERA, BASE); g, lit = globe(CAMERA, BASE + ['JPN'])
    path = japan(g); m = cover(path); line = cover(path, 5)
    img = rest.astype(np.float32) * .62; halo = ndi.gaussian_filter(m, 16)[..., None]; img *= 1 - .45 * halo
    top = np.clip(lit.astype(np.float32) * 1.10, 0, 255); img = img * (1 - m[..., None]) + top * m[..., None]; img = img * (1 - line[..., None]) + 255 * line[..., None]
    s.blit(np.clip(img, 0, 255).astype(np.uint8), 0, 0)
    ox, oy = (v / 3 for v in g.project(*OSAKA)[:2]); print('Osaka', ox, oy)
    # where it would land, in the slot where the counts sit
    text(s, 'Osaka', 201, 104, size=48, tracking_em=-.025, align='center', **BIG)
    text(s, 'Japan, your 19th country', 201, 128, size=17, width='semiexpanded', weight='semibold', align='center', color=0xFFB9AEFF)
    # the pull: from the empty slot of the plus to the finger
    ax, ay = 350, 822; fx, fy = ox + 7, oy + 40; p = skia.Path(); p.moveTo(ax - 6, ay - 38); p.quadTo(ax - 6, fy + 70, fx + 24, fy + 22)
    s.c.drawPath(p, paint(T.WHITE, .85, stroke=3, dash=(.1, 9))); s.changed()
    lx, ly = lens(s)
    # a short tie from the loupe to the spot
    a = np.arctan2(oy - LC[1], ox - LC[0]); s.c.drawLine(LC[0] + np.cos(a) * (LR + 3), LC[1] + np.sin(a) * (LR + 3), ox, oy, paint(T.WHITE, .95, stroke=2))
    pin_big(s, lx, ly, r=13)
    pin_big(s, ox, oy, r=9)
    s.c.drawCircle(fx, fy, 27, paint(T.WHITE, .30)); s.c.drawCircle(fx, fy, 27, paint(T.WHITE, .75, stroke=1.6)); s.changed()
    # bottom: what letting go does, and the slot to put it back
    dark_glass(s, 21, 791, 286, 62, tint=.5); text(s, 'Let go to add Osaka', 164, 828.5, size=19, align='center', **BIG)
    s.c.drawCircle(ax, ay, 30, paint(T.BLACK, .35)); s.c.drawCircle(ax, ay, 30, paint(T.WHITE, .85, stroke=2, dash=(5, 6.2))); icon(s, 'x', ax, ay, 22, T.WHITE)
    status_bar(s); home_indicator(s); print(s.save(OUT + '02-pull-a-pin.png'))


def after():
    s = Screen(); g, rest = globe(CAMERA, BASE); g, lit = globe(CAMERA, BASE + ['JPN'])
    ox, oy = (v for v in g.project(*OSAKA)[:2]); yy, xx = np.mgrid[0:2622, 0:1206].astype(np.float32); r = np.hypot(xx - ox, yy - oy)
    path = japan(g); m = cover(path); line = cover(path, 5); W = 205                                        # the front of the colour, px from the pin
    k = np.clip((W - r) / 3 + .5, 0, 1); f = rest.astype(np.float32)
    f = f + (lit.astype(np.float32) - f) * (k * np.maximum(m, line))[..., None]
    band = np.exp(-((r - W + 14) / 15) ** 2) * m; f = f + (255 - f) * (band * .85)[..., None]                  # wet bright edge on the land
    for d, w, al in ((26, 7, .55), (62, 5, .26)): ring = np.clip(1 - np.abs(r - W - d) / w, 0, 1) * (1 - m); f = f + (255 - f) * (ring * al * 1.25)[..., None]   # and two ripples over the sea
    s.blit(np.clip(f, 0, 255).astype(np.uint8), 0, 0)
    marker(s, ox / 3, oy / 3, 24)
    counts(s, [('19', 'countries', 0xFFB9AEFF), ('23', 'states', T.WHITE), ('161', 'cities', T.WHITE)])
    nav3.tab_bar3(s, 0); add_button4(s)
    dark_glass(s, 21, 727, 172, 48, tint=.5); w = text(s, 'Osaka added', 39, 756.5, size=16, weight='semibold')
    dark_glass(s, 301, 727, 80, 48, tint=.5); text(s, 'Undo', 341, 756.5, size=16, weight='semibold', align='center')
    # the new sticker goes to the Passport tab, not the map
    sticker(s, 'japan', 243, 748, 82, -7)
    status_bar(s); home_indicator(s); print(s.save(OUT + '02b-let-go.png'))


if __name__ == '__main__': after() if 'b' in sys.argv[1:] else main()
