"""Polish test `book`: today's Passport drawing code with three things as settings, patched in at run time (no older file is touched).
use(cure): 'violet' or 'navy' -> ground with a glow, glass that takes the page's colour, tab bar and pager to match.
book(True): the open page drawn as a book. Import this BEFORE a screen's own module draws anything, call use() first."""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9']
import math, numpy as np, skia
import u_kit as U, x_shared as X_, y_passport_common as Y7, q_passport_common as Q
from q_passport_common import *
from functools import lru_cache
OUTB = '/home/user/v2/out/v9t/book/'
_h = lambda v: np.array([v >> 16 & 255, v >> 8 & 255, v & 255], np.float32)
# glow: colour of the ground at 0, .55, .72, .88, 1 of the way out (the book itself hides everything up to about .62)
CURES = dict(
    violet=dict(stops=(0x3F3192, 0x392C86, 0x2F2472, 0x221958, 0x191241), dot=0xFF9A95BE, shade=0xFF0A0624, tint=.72, body=0x261E50, lift=.30),
    navy=dict(stops=(0x1A4877, 0x17416E, 0x123460, 0x0C2145, 0x09142E), dot=0xFF8A9BB8, shade=0xFF020814, tint=.72, body=0x122440, lift=.30))
C = dict(CURES['violet']); BOOK = [False]
GLOW = (201, 400, 372, 500)                                    # centre and half-axes of the lit ellipse, in points

@lru_cache(None)
def _ground(stops):
    """One ellipse of light behind the book, computed (not a skia gradient) so it can be dithered: no bands on a dark ground."""
    H, W = 2622, 1206; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); cx, cy, a, b = GLOW
    t = np.hypot(((xx + .5) / 3 - cx) / a, ((yy + .5) / 3 - cy) / b); s_ = np.array([_h(v) for v in stops]); k = (0, .55, .72, .88, 1.0)
    from scipy.interpolate import PchipInterpolator
    f = PchipInterpolator(k, s_); g = f(np.clip(t, 0, 1)); n = np.random.default_rng(3).random((H, W, 1)) + np.random.default_rng(4).random((H, W, 1)) - 1
    return np.clip(g + .5 + n * .9, 0, 255).astype(np.uint8)
def ground9(s): s.blit(_ground(C['stops'])); s.changed()

def glass9(s, x, y, w, h, r=None, sdf=None):
    """u_kit.glass with the page let through: tint .72 for .93, the body near neutral, a little of the glass's own light."""
    nav = U.nav; keep = nav._sdf, nav.BODY, nav.LIFT
    try:
        nav.BODY = _h(C['body']) / 255; nav.LIFT = keep[2] * C['lift']
        if sdf: nav._sdf = sdf
        nav.dark_glass(s, x, y, w, h, rt=r, blur=24, tint=C['tint'], shadow=C.get('shadow', .16))
    finally: nav._sdf, nav.BODY, nav.LIFT = keep

def tab_bar9(s, selected=0, dot=None, dot_color=PINK):
    """As the kit's; the ring round the dot takes the glass's colour instead of a fixed charcoal."""
    x, y, w, h = BAR; glass9(s, x, y, w, h); step = (w - 8) / 3
    s.c.drawPath(capsule(x + 4 + step * selected, y + 4, step, h - 8), paint(WHITE, .17)); s.changed()
    for i, (name, ic, size) in enumerate(U.nav3.TABS3):
        cx = tab_x(i); col = WHITE if i == selected else T.rgba(WHITE, .84)
        nav._seen(s, name, cx - 26, y + 40, 52, 12, col); icon(s, ic, cx, y + 22, size - 1, col, weight='fill'); put(s, name, cx, y + 49.6, 'label', col, 'center')
    if dot is not None:
        cx = tab_x(dot) + 13; p = s.snapshot()[int((y + 26) * 3), int((x + 8 + step * selected) * 3), :3]
        s.c.drawCircle(cx, y + 12, 6.6, paint(0xFF000000 | int(p[0]) << 16 | int(p[1]) << 8 | int(p[2]))); s.c.drawCircle(cx, y + 12, 4.8, paint(dot_color)); s.changed()

def pager9(s, n):
    m = Q.LINE_Y - 5.4; x = 201 - (18 + 6 + 6 + 12) / 2
    for i in range(3): q = 18 if i == n - 1 else 6; s.c.drawPath(rrect(x, m - 3, q, 6, 3), paint(WHITE if i == n - 1 else C['dot'])); x += q + 6
    s.changed()
    if n > 1: icon(s, 'caret-left', 20, m, 15, WHITE, weight='bold'); s.changed(); say(s, NAMES3[n - 2], 32, Q.LINE_Y, 'caption', WHITE2)
    if n < 3: icon(s, 'caret-right', 382, m, 15, WHITE, weight='bold'); s.changed(); say(s, NAMES3[n], 370, Q.LINE_Y, 'caption', WHITE2, 'right')
WHITE2 = T.rgba(WHITE, .74)                                     # the quiet line stands on a lighter ground now, so it is a step lighter too

# ---------- cloth: a fine weave, light and dark threads, on every bit of cobalt ----------
@lru_cache(None)
def _cloth():
    """One 900 px tile of book cloth: threads about 1.4 px thick each way, no two quite alike. Mean 128, so it neither lightens nor darkens."""
    from scipy.ndimage import gaussian_filter as G
    r = np.random.default_rng(11); n = 900; yy, xx = np.mgrid[0:n, 0:n]
    a = G(r.normal(size=(n, n)), (.6, 4), mode='wrap'); b = G(r.normal(size=(n, n)), (4, .6), mode='wrap'); w = np.where((xx // 2 + yy // 2) % 2, a / a.std(), b / b.std())
    w = G(w, .45, mode='wrap'); w = w / w.std(); g = np.clip(128 + w * 40, 0, 255).astype(np.uint8)
    return skia.Image.fromarray(np.ascontiguousarray(np.dstack([g, g, g, np.full_like(g, 255)])), colorType=skia.kRGBA_8888_ColorType)
def cloth(s, path, al=.16):
    c = s.c; c.save(); c.clipPath(path, True); m = skia.Matrix(); m.setScale(1 / 3, 1 / 3)
    p = skia.Paint(Shader=_cloth().makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, skia.SamplingOptions(skia.FilterMode.kNearest), m), Alphaf=al); p.setBlendMode(skia.BlendMode.kSoftLight); c.drawPaint(p); c.restore()

# ---------- the open page ----------
def page9(n):
    """q_passport_common.page7 on the new ground; everything the same unless BOOK is on."""
    s = new_screen(); ground9(s); X, Y, W, H = PX0, PY0, PW, PH; c = s.c
    Y7.cover_button(s)
    if BOOK[0]: sys.modules[__name__].BOOKPAGE(s, n)
    else:
        cov = rrect(X - 8, Y - 5, W + 20, H + 10, 17); shadow(s, cov, dy=14, blur=20, alpha=.70, color=C['shade']); c.drawPath(cov, paint(COVER))
        for k in range(4): o = 8 - k * 2; c.drawPath(rrect(X, Y, W + o, H, (4, 14, 14, 4)), paint(CREAM if k % 2 else T.mix(CREAM, INK, .3)))
        page = rrect(X, Y, W, H, (4, 14, 14, 4)); c.drawPath(page, paint(CREAM)); c.save(); c.clipPath(page, True); pattern(c, X + W * .56, Y + 440)
        c.drawRect(skia.Rect.MakeLTRB(L, Y + 42, R, Y + 44), paint(COVER)); c.drawRect(skia.Rect.MakeXYWH(X, Y, 9, H), paint(INK, .07)); c.drawRect(skia.Rect.MakeXYWH(X + 9, Y, 1, H), paint(INK, .16)); c.restore()
    Y7.header(s, NAMES3[n - 1], Y + 21); s.changed(); WORDS.clear(); COVERS.clear(); INKED.clear(); Y7.pager(s, n); return s

def use(cure, book=False, **kw):
    C.clear(); C.update(CURES[cure]); C.update(kw); BOOK[0] = book; old = {id(f) for f in _GL}
    for m in list(sys.modules.values()):
        d = getattr(m, '__dict__', None)
        if not d or m is sys.modules[__name__]: continue
        if id(d.get('glass')) in old: d['glass'] = glass9
        if id(d.get('tab_bar')) in _TB: d['tab_bar'] = tab_bar9
        if d.get('page7') is _P7: d['page7'] = page9
        if d.get('pager') is _PG: d['pager'] = pager9
_GL = (U.glass,); _TB = {id(U.tab_bar)}; _P7, _PG = Q.page7, Q.pager
glass = glass9; tab_bar = tab_bar9
def done(s, name, dot=None):
    s.changed(); U.chrome(s, 2, dot=dot); status_bar(s); home_indicator(s); nav.report(); print(s.save(name if name.startswith('/') else OUTB + name))
