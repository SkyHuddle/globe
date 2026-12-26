"""Stick it in yourself, v9: the navy ground and the page as a book (q_passport_common), the calm page of stickers (q_stickers_page), one cream backing paper,
plain stickers without a globe (q_stick_it_in_plain), and a sticker that really bends:
peeled(...) rolls one corner round a cylinder and shows its paper back, the same backing paper as passport/04 (faint printed globe).
page(n) open Countries page · space_for(..., lit=) a dashed place · card(...) · held(...) a sticker in the air · press_mark(...) · end8(...)."""
import q_air                                                 # more air after a figure that ends in 1
import q_stick_it_in_plain                                    # first: it puts the new plain sticker in its place
from y_stick_it_in_common import *
import y_stick_it_in_common as Y
import q_passport_common as Q8, q_stickers_page as SP
from scipy import ndimage as _nd
OUT8 = '/mnt/project-files/mockups/v9/stick-it-in/'; NAVY = Q8.GROUND8
PAPER_BACK, PAPER_SHADE = (0xF7, 0xF5, 0xF0), (0x7D, 0x80, 0xA2)
LIFT = (.30, -.33, -40)                                       # the default corner: fold point in sticker widths, and the way it bends
BIG = '/home/user/v2/out/v9/app-store/st_%s.png'                # drawn again at 900 px (q_store_stickers.py): smooth edges when a sticker is held large
@lru_cache(None)
def big(k):
    import os
    if k in ('japan', 'united_states'): return Q8.flat_art(k)          # flat: no decorative fold
    if not os.path.exists(BIG % k): return Y._body(k)
    a = skia.Image.open(BIG % k).toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType).copy(); al = a[..., 3].astype(np.float32); a[..., 3] = (np.clip((al - 150) / 100, 0, 1) * 255).astype(np.uint8)
    return skia.Image.fromarray(np.ascontiguousarray(a), colorType=skia.kRGBA_8888_ColorType).withDefaultMipmaps()

def page(n=20, footer=False, bare=False):
    """footer: its page turner. bare: a sticker is in the air, so "Cover" and share step back."""
    keep = PC.pager, PC.cover_button, PC.ground, Q8.share_button
    def g(s): s.c.clear(NAVY); s.changed()
    def both(s):
        a = s.snapshot()[..., :3].astype(np.float32) if bare else None; keep[1](s); keep[3](s); s.changed()
        if bare: s.blit(np.clip(a * .7 + s.snapshot()[..., :3].astype(np.float32) * .3 + .5, 0, 255).astype(np.uint8)); s.changed()      # still there at 30%, so nothing jumps when you let go
    try:
        if not footer: PC.pager = lambda *_: None
        PC.cover_button, PC.ground = both, g; s = PC.page7(2)
    finally: PC.pager, PC.cover_button, PC.ground = keep[:3]
    SP.header_count(s, n); return s

# ---------- the bend ----------
@lru_cache(None)
def _back():
    """Backing paper, 900 px for 1.5 sticker widths: the cover's globe, small and faint, on a slant."""
    a = np.zeros((900, 900, 4), np.uint8); S = skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(900, 900, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType), a, 3600); c = S.getCanvas()
    c.clear(skia.Color(*PAPER_BACK)); p = paint(COVER, .26, stroke=2.4); g = 21
    for j in range(-2, 16):
        for i in range(-2, 12):
            u, v = i * 92 + (j % 2) * 46, j * 66 + i * 9; c.drawCircle(u, v, g, p); c.drawOval(skia.Rect.MakeLTRB(u - g * .5, v - g, u + g * .5, v + g), p); c.drawLine(u, v - g, u, v + g, p)
            for f in (-.45, .45): c.drawLine(u - g * .89, v + g * f, u + g * .89, v + g * f, p)
    S.flushAndSubmit(); return a[..., :3].astype(np.float32) / 255

def peeled(k, fold=LIFT, r=.105, stop=150, cone=.5):
    """The sticker with one corner rolled back. fold: (x, y) on the fold line in sticker widths from the centre, and the direction the corner points before it bends.
    The corner goes round a cylinder of radius r (a little wider at one end, as vinyl does) and leaves it at `stop` degrees. -> picture, and the flap alone."""
    im = big(k); a = im.toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType).astype(np.float32) / 255; N = a.shape[0]; A = a[..., 3]; rgb = a[..., :3] * A[..., None]
    v = (np.arange(N) + .5) / N * BOX - BOX / 2; x, y = np.meshgrid(v, v); px, py, ang = fold; nx, ny = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    d = (x - px) * nx + (y - py) * ny; t = -(x - px) * ny + (y - py) * nx; Rr = np.clip(r * (1 + cone * t), r * .55, r * 1.7); tm = math.radians(stop)
    def take(img, s, order=1): return _nd.map_coordinates(img, [(y + (s - d) * ny + BOX / 2) / BOX * N - .5, (x + (s - d) * nx + BOX / 2) / BOX * N - .5], order=order, mode='constant')
    q = np.clip(d / Rr, 0, 1); sf = np.where(d <= 0, d, Rr * np.arcsin(q)); edge = np.clip((Rr - d) * N / BOX + .5, 0, 1); dm = Rr * math.sin(tm)
    th = np.where(d > dm, np.pi - np.arcsin(q), tm); sb = np.where(d > dm, Rr * th, Rr * tm + (dm - d) / abs(math.cos(tm)))
    fa = take(A, sf) * edge; f = np.stack([take(rgb[..., i], sf) for i in range(3)], -1) * edge[..., None]
    f *= (1 - .42 * q ** 2.2)[..., None]; gl = (.34 * np.exp(-((d / Rr + .62) / .42) ** 2) * fa)[..., None]; f = f + (fa[..., None] - f) * gl      # light runs along the vinyl just before it turns
    ba = take(A, sb) * edge; tex = np.stack([_nd.map_coordinates(_back()[..., i], [(y + (sb - d) * ny + BOX / 2) / BOX * 900 - .5, (BOX / 2 - (x + (sb - d) * nx)) / BOX * 900 - .5], order=1, mode='wrap') for i in range(3)], -1)
    u = np.clip((np.pi - th) / (np.pi / 2), 0, 1); far = np.clip((dm - d) / .30, 0, 1)
    b = np.where(d > dm, 1.0 - .80 * np.clip((u - .30) / .70, 0, 1) ** 1.1, 1.0 - .10 * far); b -= .24 * np.exp(-((d - dm) / (Rr * .22)) ** 2)      # bright on the lit side, a soft trough where it leaves the roll
    rim = np.clip(ba - _nd.gaussian_filter(ba, N / 900 * 2.2), 0, 1) * 1.1; sh = np.array(PAPER_SHADE, np.float32) / 255
    bk = tex * (sh + (1 - sh) * np.clip(b, 0, 1)[..., None]); bk = bk * (1 - .22 * np.clip(rim, 0, 1))[..., None]
    k9 = N / 900; shade = np.zeros_like(ba)
    for off, sg, al in ((5, 5, .58), (13, 17, .46)): shade = np.maximum(shade, al * _nd.shift(_nd.gaussian_filter(ba, sg * k9), (off * k9, -off * .5 * k9), order=1))
    f *= (1 - shade)[..., None] + shade[..., None] * np.array([.06, .08, .20], np.float32) * .5
    out = np.concatenate([bk * ba[..., None] + f * (1 - ba[..., None]), (ba + fa * (1 - ba))[..., None]], -1)
    mk = lambda z: skia.Image.fromarray(np.ascontiguousarray((np.clip(z, 0, 1) * 255 + .5).astype(np.uint8)), colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType).withDefaultMipmaps()
    return mk(out), mk(np.concatenate([np.zeros_like(tex), ba[..., None]], -1))
_peel = lru_cache(None)(peeled)

def _cast(c, im, r, cx, cy, tilt, dx, dy, b, al, col=0xFF080A1C):
    c.save(); c.translate(cx + dx, cy + dy); c.rotate(tilt); c.drawImageRect(im, r, LIN, skia.Paint(AntiAlias=True, ImageFilter=skia.ImageFilters.Blur(b, b), ColorFilter=skia.ColorFilters.Blend(T.rgba(col, al), skia.BlendMode.kSrcIn))); c.restore()

def held(c, k, cx, cy, w, tilt, fold=LIFT, high=1., **kw):
    """A sticker off the page. high 0: lying down with a corner up; 1: well above the page. Its shadow drops away and softens as it rises."""
    im, _ = _peel(k, fold, **kw); n = w * BOX; r = skia.Rect.MakeXYWH(-n / 2, -n / 2, n, n); h = high
    L_ = ((15 * h, 40 * h, 17 * h, .44), (7 * h, 18 * h, 8 * h, .26), (2 * h, 5 * h, 3 * h, .20)) if h > .2 else ()
    for q in L_: _cast(c, im, r, cx, cy, tilt, *q)
    if h <= .2:
        for q in ((0, 1.4, 1.5, .42), (0, 2.6, 4, .20), (2.5, 5, 4, .22)): _cast(c, im, r, cx, cy, tilt, *q)
    c.save(); c.translate(cx, cy); c.rotate(tilt); c.drawImageRect(im, r, LIN); c.restore()

# ---------- places ----------
EDGE = Q8.page_shape(False)                                   # the page's own outline: nothing that lies on it runs over its foot or its edge
def wall20(): return SP.layout(20)
def slot(A, k='australia'): return next(tuple(i) for i in A if i[0] == k)
def _around(p, o):
    f = skia.Path(); skia.Paint(Style=skia.Paint.kStrokeAndFill_Style, StrokeWidth=2 * o, StrokeJoin=skia.Paint.kRound_Join).getFillPath(p, f, None, 8); f.setFillType(skia.PathFillType.kWinding); return skia.Simplify(f)

_space = Y.space_for
def space_for(s, k, cx, cy, w, tilt, words=None, q='OC', up=0, dx=1, lit=False):
    """lit: the sticker is over it. The place fills with its colour and glows, so you know that letting go will work."""
    if lit:
        c = s.c; p = outline(k, w + 2); c.save(); c.clipPath(EDGE, True); c.translate(cx, cy); c.rotate(tilt); c.drawPath(_around(p, 5), paint(COL[q], .85, blur=6)); c.drawPath(p, paint(CREAM)); c.drawPath(p, paint(COL[q], .62)); d = paint(COVER, stroke=2.2); d.setPathEffect(skia.DashPathEffect.Make([6, 4], 0)); c.drawPath(p, d); c.restore(); s.changed()
    else: _space(s, k, cx, cy, w, tilt, words, q, up, dx)

def press_mark(s, k, cx, cy, w, tilt, q='OC'):
    """The moment after: the page gives a little under the thumb, and the sticker's own outline runs outward once and fades."""
    c = s.c; c.save(); c.clipPath(EDGE, True); c.saveLayer(None, None); c.translate(cx, cy); c.rotate(tilt); p = outline(k, w)
    c.drawPath(_around(p, 9), paint(COL[q], .30, blur=5))
    for o, wd, al in ((8.6, 1.2, .55), (5.0, 2.4, 1.0)): c.drawPath(_around(p, o), paint(COL[q], al, stroke=wd))
    c.drawPath(_around(p, 2.2), paint(WHITE, .95, blur=1.2)); c.save(); c.translate(0, -.6); c.drawPath(_around(p, 1.6), paint(0xFF14110A, .40, blur=1.6)); c.restore()
    c.rotate(-tilt); c.translate(-cx, -cy); e = X + W; q = paint(shader=linear(e - 12, 0, e, 0, [0xFF000000, 0x8A000000, 0x00000000], [0, .5, 1])); q.setBlendMode(skia.BlendMode.kDstIn); c.drawRect(skia.Rect.MakeLTRB(X - 40, Y0, e + 20, Y0 + H), q); q = paint(shader=linear(0, 687, 0, 696.5, [0xFF000000, 0x8A000000, 0x00000000], [0, .5, 1])); q.setBlendMode(skia.BlendMode.kDstIn); c.drawRect(skia.Rect.MakeLTRB(X - 40, Y0, e + 20, Y0 + H), q)      # it runs out before the page's edges, right and foot, instead of being cut there
    c.restore(); c.restore(); s.changed()
Y0 = PC.PY0

# ---------- the paper card ----------
CARD = (16, 719, 370, 60)                                     # 12 under the book, 12 above the bar
CARD_ST = ('australia', 49, 745, 54, -5)                       # the sticker on its paper, its free corner standing over the paper's edge
CARD_FOLD = (.212, -.20, -30); CUT = 9                         # CUT: the paper's own small folded corner, 5 clear of the button
def card(s, title, sub, tx=88, button='Stick it for me', stickers=(('australia', *CARD_ST[1:]),), hole=None, fold=CARD_FOLD):
    """The stickers' own backing paper: the sticker, a bold line and a quiet one, one button. The top sticker already has one corner up: that is the invitation to pull."""
    under, top = stickers[:-1], stickers[-1] if stickers else None
    x, y, w, h = CARD; Q8.paper_strip(s, x, y, w, h, cut=CUT, plain=(tx - 7, x + w)); c = s.c      # the print stays under the stickers; words and button stand on clean paper
    if hole:
        k, ax, ay, aw, at = hole; p = outline(k, aw); c.save(); c.translate(ax, ay); c.rotate(at); c.drawPath(p, paint(0xFFE4DED1)); c.save(); c.clipPath(p, True); q = skia.Path(p); q.offset(0, 1.8); c.drawPath(q, paint(0xFFEFEADF)); c.restore(); c.drawPath(p, paint(0xFFB5AC9A, stroke=1)); c.restore()
    for q in under: stick(c, *q)
    s.changed(); m = y + h / 2; say(s, title, tx, m - 4.6, 'caption', INK, strong=True); say(s, sub, tx, m + 15.4, 'caption', INK_2)
    if button: g = (h - HEIGHT.button) / 2; bw = wide(button, 'body', True) + 33; bx = x + w - g - bw; primary_button(s, button, bx, y + g, bw, on='paper'); print('   words end', round(tx + max(wide(title, 'caption', True), wide(sub, 'caption')), 1), 'button from', round(bx, 1))
    if top: held(s.c, *top, fold=fold, high=0, r=.085, stop=146); s.changed()
HOLE = ('australia', *CARD_ST[1:])

UP22 = 100.3                                                  # the first row stands 9 under the rule, as on every Countries page
def wall22():
    """Twenty-two: a sixth row begins and the page has scrolled to its end: the first row has gone up under the rule."""
    return [list(q) for q in LAST_ROW] + [[k, x, y - UP22, w, t] for k, x, y, w, t in SP.WALL if y > 230]
LAST_ROW = (('ireland', 165.5, 643, 78, 3), ('new_zealand', 75, 642, 80, -3))
def scrolled(s, draw, top=False, foot=False):
    """Draw into the page's window; stickers fade where they leave it. No scroll mark: the page is at rest, and the phone hides it then."""
    c = s.c; c.save(); c.clipPath(EDGE, True); c.saveLayer(None, None); draw()
    def melt(y0, y1): q = paint(shader=linear(0, y0, 0, y1, [0xFF000000, 0x80000000, 0x00000000], [0, .45, 1])); q.setBlendMode(skia.BlendMode.kDstIn); c.drawRect(skia.Rect.MakeLTRB(X - 40, Y0 - 40, X + W + 40, Y0 + H + 40), q)      # the stickers melt; the paper under them stays
    if foot: melt(668, 697)
    if top: melt(170, 164)
    c.restore(); c.restore(); s.changed()

def finger(c, x, y, r=21): Y.touch(c, x, y, r)

def end8(s, name, dot=None, over=None, dot_color=PINK, folder=OUT8):
    s.changed(); chrome(s, 2, dot=dot, dot_color=dot_color); s.changed()
    if over: over(s.c); s.changed()
    status_bar(s); home_indicator(s); import os; os.makedirs(folder, exist_ok=True); print(s.save(folder + name))
