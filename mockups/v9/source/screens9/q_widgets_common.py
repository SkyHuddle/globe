"""The widgets, drawn in points of their own (small 162 x 162, medium 344 x 162, round 72, rectangle 160 x 72), at any scale.
number(s, x, y, mode) · newest(s, x, y, mode) · globe(s, x, y, mode) · lock_round(s, x, y) · lock_rect(s, x, y)      mode: 'dark' | 'light'"""
import q_air                                                 # more air after a figure that ends in 1
from q_store_common import *
from q_store_common import _body
from kit.chrome import status_bar, home_indicator
OUT = V8 + 'widgets/'; SCRW = '/home/user/v2/out/v9/widgets/'
AIR = 0xFF17416E                                             # the lit air behind the ball, as on the Map
SM, MD, RAD = 162, 344, 24
CREAM, PAPER_LINE, EDGE = 0xFFF6F1E6, 0x1A14110A, 0x3014110A
SHARE = [('NA', 5), ('SA', 3), ('EU', 9), ('AF', 1), ('AS', 1)]; assert sum(n for _, n in SHARE) == 19      # the 19 countries by continent
XB = dict(width='semiexpanded', weight='bold')


def box(s, x, y, w, fill, line=None, lift=True, h=SM, r=RAD):
    p = rrect(x, y, w, h, r)
    if lift: shadow(s, p, dy=5, blur=9, alpha=.20, color=0xFF101828)
    s.c.drawPath(p, paint(fill))
    if line: s.c.drawPath(rrect(x + .35, y + .35, w - .7, h - .7, r - .35), paint(line, stroke=.7))
    s.changed(); return p


def tone(mode): return (0xFF0F1013, WHITE, T.rgba(WHITE, .82), 0x24FFFFFF) if mode == 'dark' else (CREAM, INK, T.rgba(INK, .80), PAPER_LINE)


def band(s, x, y, w, h, paper=False):
    """The app's one continent bar (u_kit.continent_bar), as on the passport. y: its middle. h: its whole height with the white rim, never under 14 here: smaller, the rim
    is a hair and the bar falls apart into five chips. paper: on cream, a warm and stronger shadow draws the rim's edge."""
    continent_bar(s, x - 1, y - h / 2, w + 2, h, shade=0xFF2A1F08 if paper else 0xFF000000, soft=1.35 if paper else 1.)


def number(s, x, y, mode='dark', lift=True):
    """Small: the count, the word, the band."""
    bg, a, b, ln = tone(mode); p = box(s, x, y, SM, bg, ln, lift)
    if mode == 'dark':                                       # the same lit navy air as on the medium one
        s.c.drawPath(p, paint(shader=skia.GradientShader.MakeRadial(skia.Point(x + 26, y + 20), 215, [T.rgba(AIR, .92), T.rgba(AIR, .62), T.rgba(AIR, .22), T.rgba(AIR, 0)], [0, .36, .72, 1]))); s.c.drawPath(rrect(x + .35, y + .35, SM - .7, SM - .7, RAD - .35), paint(ln, stroke=.7)); s.changed()
    text(s, '19', x + 16.5, y + 84, size=92, color=a, tracking_em=-.05, **XB); text(s, 'countries', x + 17, y + 109, size=20, color=a, tracking_em=-.012, **XB)
    band(s, x + 17, y + 136, SM - 34, 18, mode == 'light'); s.changed()


def newest(s, x, y, mode='dark', lift=True, k='bahamas', name='Bahamas', q='NA'):
    """Small: the newest sticker, 16 clear of every edge it comes near. It carries its own name, so nothing stands under it. Its continent's colour in light and dark."""
    a = np.asarray(Image.open(BIG % k).convert('RGBA'))[..., 3]; m = np.asarray(Image.fromarray(a).rotate(4, Image.BICUBIC)) > 215; ys, xs = np.nonzero(m.any(1))[0], np.nonzero(m.any(0))[0]; n = m.shape[0]; z = 1.5 / n
    w = min((SM - 32) / ((xs[-1] - xs[0] + 1) * z), (SM - 32) / ((ys[-1] - ys[0] + 1) * z)); cx = SM / 2 - ((xs[0] + xs[-1] + 1) / 2 - n / 2) * z * w; cy = SM / 2 - ((ys[0] + ys[-1] + 1) / 2 - n / 2) * z * w
    bg = COL[q]; p = box(s, x, y, SM, bg, None, lift)
    s.c.save(); s.c.clipPath(p, True); stick(s.c, k, x + cx, y + cy, w, -4); s.c.restore(); s.changed()


def _turned():
    """The Map's own ball, turned a little west: it runs off the widget's left edge, and so the Americas and Europe both stay in view."""
    import q_globe as QG
    f = SCRW + f'ball_v{QG.VERSION}_w.png'; os.makedirs(SCRW, exist_ok=True)
    if not os.path.exists(f): Image.fromarray(QG.ball(1200, camera=dict(QG.CAMERA, lat0=32, lon0=-66))).save(f)
    return f


@lru_cache(None)
def _ball(glow):
    a = np.asarray(Image.open(_turned()).convert('RGBA')).astype(np.float32); n = a.shape[0]; yy, xx = np.mgrid[0:n, 0:n] - (n - 1) / 2; d = np.hypot(yy, xx); R = n / 2.4
    if not glow: a[..., 3] *= np.clip(R - d + .5, 0, 1)              # the ball alone, for light grounds
    else: a[..., 3] *= np.where(d > R, .72 * np.clip((n / 2 - d) / 60, 0, 1), 1)
    a = np.round(a).astype(np.uint8); return skia.Image.fromarray(np.ascontiguousarray(a), skia.kRGBA_8888_ColorType, skia.kUnpremul_AlphaType).withDefaultMipmaps()


def ball(s, cx, cy, d, glow=True):
    if not glow:
        c = s.c; c.drawOval(skia.Rect.MakeXYWH(cx - d * .40, cy + d * .40, d * .8, d * .14), paint(0xFF2A2314, .30, blur=5))
    z = d * 1.2; s.c.drawImageRect(_ball(glow), skia.Rect.MakeXYWH(cx - z / 2, cy - z / 2, z, z), LIN); s.changed()


def globe(s, x, y, mode='dark', lift=True):
    """Medium: the lit globe, large, running off the left edge and off the top and foot; then the three counts, the first one leads."""
    bg, a, b, ln = tone(mode); p = box(s, x, y, MD, bg, ln, lift); s.c.save(); s.c.clipPath(p, True); bx, by, bd = x + 65, y + SM / 2 + 3, 194
    if mode == 'dark': s.c.drawPath(p, paint(shader=skia.GradientShader.MakeRadial(skia.Point(bx - 8, by - 8), 250, [T.rgba(AIR, .95), T.rgba(AIR, .95), T.rgba(AIR, .42), T.rgba(AIR, 0)], [0, .36, .60, 1])))
    ball(s, bx, by, bd, mode == 'dark'); s.c.restore()
    X = x + 178; w = text(s, '19', X, y + 69.5, size=62, color=a, tracking_em=-.045, **XB); text(s, 'countries', X, y + 92.8, size=17, color=a, tracking_em=-.012, **XB)
    band(s, X, y + 111, MD - 178 - 17, 14, mode == 'light'); text(s, '23 states \u00b7 164 cities', X, y + 138.5, size=14.5, width='normal', weight='semibold', color=b); s.changed()


def lock_plate(s, p, col): s.c.drawPath(p, paint(col, .14 if col == WHITE else .10)); s.changed()


def lock_round(s, x, y, col=WHITE):
    p = skia.Path(); p.addCircle(x + 36, y + 36, 36); lock_plate(s, p, col)
    text(s, '19', x + 36, y + 42, size=33, color=col, align='center', tracking_em=-.04, **XB); text(s, 'countries', x + 36, y + 55.5, size=11, width='normal', weight='semibold', color=col, align='center', tracking_em=-.01); s.changed()


def lock_rect(s, x, y, col=WHITE):
    """One colour only, so no continent bar: without its colours it says nothing. Two lines of words, the count large."""
    lock_plate(s, rrect(x, y, 160, 72, 17), col); w = text(s, '19', x + 12, y + 38, size=36, color=col, tracking_em=-.035, **XB)
    text(s, 'countries', x + 12 + w + 6, y + 38, size=17, color=col, tracking_em=-.01, **XB)
    text(s, '23 states \u00b7 164 cities', x + 12, y + 58, size=12.5, width='normal', weight='semibold', color=col); s.changed()
