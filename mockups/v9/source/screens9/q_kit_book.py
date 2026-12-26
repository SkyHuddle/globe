"""The passport as an object (v9): its navy ground, its cloth, the open page, the stickers' backing paper. Light to import (kit + numpy + skia), so any flow may use a part.

    navy_ground(s)                          the Passport's ground: navy with a soft glow behind the book. Also tells the glass which page it is on. Any canvas size.
    NAVY_FLAT 0xFF0C2145 · NAVY_EDGE 0xFF09142E · NAVY_GLOW 0xFF17416E      single colours, where a gradient is not possible
    NAVY_SHADE 0xFF020814                   shadows on it (never black)      NAVY_VEIL (0xFF040A18, .55)   what dims it behind a menu or a sheet
    NAVY_DOT 0xFF8A9BB8                     the resting page dots
    cloth(s, path, al=.17)                  book cloth on a bit of cobalt (needs a 3x canvas)
    open_book(s, corner=True)               cover edge, six page edges, the page, its fold; leaves s.last, the light on the lifted corner, for after the words
    page_shape(corner=True)                 the page's own outline, to clip what is printed on it.  PAGE = (left, top, right, foot)
    fold_shade(s, x0, x1, y0, y1)           the same fold over something printed across the page's inner edge
    paper_strip(s, x, y, w, h, words=None)  a strip of backing paper with small globes and one turned corner. words=(x0, x1): the globes step back there; plain=(x0, x1): no globes there

THE LIFTED CORNER is on Overview and United States. On Countries it lies flat: a sticker, or the dashed place for the next one, comes to 5 points from that
corner, and a sticker cannot lie on a corner that is up. Everything else about the page is the same on all three."""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9']
import numpy as np, skia
from functools import lru_cache
from kit import tokens as T
from kit.canvas import paint, rrect, shadow, linear
import q_kit_glass as _G
WHITE, INK, COVER, CREAM = 0xFFFFFFFF, 0xFF14110A, 0xFF2838B4, 0xFFF6F1E7
STOPS = (0x1A4877, 0x17416E, 0x123460, 0x0C2145, 0x09142E); AT = (0, .55, .72, .88, 1.)      # the book itself hides everything up to about .62
GLOW = (201, 400, 372, 500)                                   # centre and half-axes of the lit ellipse, on 402 x 874
NAVY_FLAT, NAVY_EDGE, NAVY_GLOW, NAVY_SHADE, NAVY_DOT, NAVY_VEIL = 0xFF0C2145, 0xFF09142E, 0xFF17416E, 0xFF020814, 0xFF8A9BB8, (0xFF040A18, .55)

@lru_cache(4)
def navy_pixels(w=1206, h=2622, glow=GLOW, size=(402, 874)):
    """Computed, not a skia gradient, so that it can be dithered: no bands on a dark ground. glow is in points of `size`."""
    from scipy.interpolate import PchipInterpolator
    cx, cy, a, b = glow; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); t = np.hypot(((xx + .5) * size[0] / w - cx) / a, ((yy + .5) * size[1] / h - cy) / b)
    c = np.array([[v >> 16 & 255, v >> 8 & 255, v & 255] for v in STOPS], np.float32); g = PchipInterpolator(AT, c)(np.clip(t, 0, 1)); n = np.random.default_rng(3).random((h, w, 1)) + np.random.default_rng(4).random((h, w, 1)) - 1
    return np.clip(g + .5 + n * .9, 0, 255).astype(np.uint8)
def navy_ground(s, glow=GLOW):
    H, W = s.snapshot().shape[:2]; s.changed(); s.blit(navy_pixels(W, H, tuple(glow))); s.changed(); s.page_tone = tuple(_G.NAVY); return s

# ---------- cloth: a fine weave, light and dark threads ----------
@lru_cache(None)
def _cloth():
    """One 900 px tile: threads about 1.4 px thick each way, no two quite alike. Its mean is 128, so it neither lightens nor darkens."""
    from scipy.ndimage import gaussian_filter as G
    r = np.random.default_rng(11); n = 900; yy, xx = np.mgrid[0:n, 0:n]
    a = G(r.normal(size=(n, n)), (.6, 4), mode='wrap'); b = G(r.normal(size=(n, n)), (4, .6), mode='wrap'); w = np.where((xx // 2 + yy // 2) % 2, a / a.std(), b / b.std())
    w = G(w, .45, mode='wrap'); w = w / w.std(); g = np.clip(128 + w * 40, 0, 255).astype(np.uint8)
    return skia.Image.fromarray(np.ascontiguousarray(np.dstack([g, g, g, np.full_like(g, 255)])), colorType=skia.kRGBA_8888_ColorType)
def cloth(s, path, al=.17):
    c = s.c; c.save(); c.clipPath(path, True); m = skia.Matrix(); m.setScale(1 / 3, 1 / 3)
    p = skia.Paint(Shader=_cloth().makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, skia.SamplingOptions(skia.FilterMode.kNearest), m), Alphaf=al); p.setBlendMode(skia.BlendMode.kSoftLight); c.drawPaint(p); c.restore()

# ---------- the open page ----------
BX, BY, BR, BB = 10, 114, 392, 707                            # the board: closed and open fill one rectangle
TX, TY, TR, TB = PAGE = (14.0, 116.6, 380.6, 697.2)            # the top page: the board shows 4 at the fold, 2.6 above
SHEETS, DX, DY = 6, 1.25, 1.05                                # six sheets under it, each this much further out, right and down
LIFT = (84, 70, 7.0, 6.6)                                     # how far along the foot and up the side the lifted corner starts, and how far its tip has come in
_edge = lambda k: (TX, TY, TR + DX * k, TB + DY * k)
_lin = lambda a, b, cols, pos: skia.GradientShader.MakeLinear([skia.Point(*a), skia.Point(*b)], [int(c) for c in cols], pos)
def _sheet(k): a, b, r, f = _edge(k); return rrect(a, b, r - a, f - b, (3, 13, 13, 3))
def page_shape(corner=True):
    """The top page. Lifted: foot and side bend in towards a rounded tip that is a little nearer to you."""
    if not corner: return _sheet(0)
    a, b, r, f = _edge(0); u, v, du, dv = LIFT; p = skia.Path(); p.moveTo(a, b + 3); p.quadTo(a, b, a + 3, b); p.lineTo(r - 13, b); p.arcTo(skia.Rect.MakeLTRB(r - 26, b, r, b + 26), -90, 90, False)
    A, B = (r - du, f - dv - 13), (r - du - 14.5, f - dv + .9); ta, tb = (-.26, .966), (-.972, .235)      # the tip lies between A and B; every joint shares its direction
    p.lineTo(r, f - v); p.cubicTo(r, f - v * .60, A[0] - ta[0] * 24, A[1] - ta[1] * 24, *A); p.cubicTo(A[0] + ta[0] * 7.6, A[1] + ta[1] * 7.6, B[0] - tb[0] * 7.6, B[1] - tb[1] * 7.6, *B)
    p.cubicTo(B[0] + tb[0] * 26, B[1] + tb[1] * 26, r - u * .66, f, r - u, f); p.lineTo(a + 3, f); p.quadTo(a, f, a, f - 3); p.close(); return p
def _fold(c, y0=TY, y1=TB):
    """The page sinks into the fold: dark there, gone after 40 points."""
    k = lambda a: T.rgba(0xFF2A1D10, a)
    c.drawRect(skia.Rect.MakeLTRB(TX, y0, TX + 40, y1), skia.Paint(Dither=True, Shader=_lin((TX, 0), (TX + 40, 0), [k(.50), k(.30), k(.165), k(.075), k(.025), k(0)], [0, .07, .20, .42, .70, 1])))
def fold_shade(s, x0, x1, y0, y1): c = s.c; c.save(); c.clipPath(page_shape(), True); c.clipRect(skia.Rect.MakeLTRB(x0, y0, x1, y1)); _fold(c, y0, y1); c.restore(); s.changed()
def _light(c):
    """A breath of light where the page swells, and a little shade towards the far edge."""
    c.drawRect(skia.Rect.MakeLTRB(TX + 20, TY, TX + 110, TB), skia.Paint(Dither=True, Shader=_lin((TX + 20, 0), (TX + 110, 0), [0x00FFFFFF, 0x5CFFFFFF, 0x00FFFFFF], [0, .38, 1])))
    c.drawRect(skia.Rect.MakeLTRB(TR - 90, TY, TR, TB), skia.Paint(Dither=True, Shader=_lin((TR - 90, 0), (TR, 0), [T.rgba(0xFF4A3A20, 0), T.rgba(0xFF4A3A20, .055)], [0, 1])))
def _cut_edge(c, top): c.drawPath(top, paint(shader=linear(0, TY, 0, TB, [0x00FFFFFF, 0x00FFFFFF, 0x8CFFFFFF], [0, .8, 1]), stroke=1.0))
def _curl(s):
    """After the words: a soft bright roll across the lifted corner, over everything printed there, a little shade at the tip, and the thin cut edge."""
    c = s.c; top = page_shape(); a, b, r, f = _edge(0); k = lambda a_: T.rgba(0xFF3A2A14, a_); c.save(); c.clipPath(top, True)
    c.drawRect(skia.Rect.MakeLTRB(r - 110, f - 100, r + 2, f + 2), skia.Paint(Dither=True, Shader=_lin((r - 46, f - 40), (r - 1, f + 5), [k(0), k(.06), 0x00FFFFFF, 0x9CFFFFFF, 0x30FFFFFF, k(.10)], [0, .16, .30, .56, .78, 1])))
    _cut_edge(c, top); c.restore(); s.changed()
def open_book(s, corner=True, rule=(42, 364, 161, 163), centre=(220.72, 559), sh=NAVY_SHADE):
    from p4_booklet_common import pattern
    c = s.c; cov = rrect(BX, BY, BR - BX, BB - BY, (9, 16, 16, 9))
    shadow(s, cov, dy=16, blur=20, alpha=.66, color=sh); shadow(s, cov, dy=4, blur=5, alpha=.40, color=sh); c.drawPath(cov, paint(COVER))
    c.save(); c.clipPath(cov, True)                              # the board: cloth, light along the top edge, a rounded back at the fold
    c.drawRect(skia.Rect.MakeLTRB(BX, BY, BX + 7, BB), paint(shader=linear(BX, 0, BX + 7, 0, [0x40FFFFFF, 0x12FFFFFF, 0x66060A3A], [0, .4, 1])))
    c.drawRect(skia.Rect.MakeLTRB(BX, BB - 5, BR, BB), paint(0xFF0A0E46, .28)); c.drawRect(skia.Rect.MakeLTRB(BR - 4, BY, BR, BB), paint(0xFF0A0E46, .18)); c.restore(); cloth(s, cov, .18)
    c.save(); c.clipPath(cov, True); c.drawPath(cov, paint(shader=linear(0, BY, 0, BY + 60, [0x9CFFFFFF, 0x10FFFFFF], [0, 1]), stroke=1.3)); shadow(s, _sheet(SHEETS), dy=1, blur=1.6, alpha=.55, color=0xFF050830); c.restore()      # the block sits in the board
    for k in range(SHEETS, 0, -1):
        p = _sheet(k); c.drawPath(p, paint(T.mix(CREAM, INK, .045 * k / SHEETS + .01))); c.save(); c.clipPath(p, True); c.drawPath(p, paint(0xFF6E604A, .62 if k % 3 else .85, stroke=.9)); c.restore()
    nxt = _sheet(1); top = page_shape(corner); a, b, r, f = _edge(0); c.save(); c.clipPath(nxt, True); c.drawPath(nxt, paint(T.mix(CREAM, INK, .05))); shadow(s, top, dy=.5, blur=.7, alpha=.34, color=0xFF2A1D10)
    if corner:                                                 # deepest under the tip, gone where the page lies flat
        c.saveLayer(None, None); shadow(s, top, dy=2, blur=1.4, alpha=.40, color=0xFF2A1D10); shadow(s, top, dy=4, blur=4.5, alpha=.42, color=0xFF2A1D10)
        q = skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(r - 4, f - 4), 92, [0xFF000000, 0xC0000000, 0x00000000], [0, .35, 1])); q.setBlendMode(skia.BlendMode.kDstIn); c.drawPaint(q); c.restore()
    c.restore(); c.drawPath(top, paint(CREAM)); c.save(); c.clipPath(top, True); pattern(c, *centre); _light(c); c.drawRect(skia.Rect.MakeLTRB(rule[0], rule[2], rule[1], rule[3]), paint(COVER)); _fold(c)
    if not corner: _cut_edge(c, top)
    c.restore(); s.changed(); s.last = _curl if corner else None

# ---------- the stickers' backing paper ----------
PAPER = 0xFFF7F5F0
def strip_shape(x, y, w, h, r=12, cut=9):
    """The strip, its top right corner turned over along a line, and the turned piece."""
    tri = skia.Path(); tri.moveTo(x + w - cut, y - 1); tri.lineTo(x + w + 1, y - 1); tri.lineTo(x + w + 1, y + cut); tri.close(); flat = skia.Op(rrect(x, y, w, h, (r, 0, r, r)), tri, skia.PathOp.kDifference_PathOp)
    f = skia.Path(); f.moveTo(x + w - cut, y); f.lineTo(x + w, y + cut); f.quadTo(x + w - cut * .55, y + cut * 1.02, x + w - cut * .92, y + cut * .92); f.quadTo(x + w - cut * 1.02, y + cut * .5, x + w - cut, y); f.close(); return flat, f
def paper_strip(s, x, y, w, h, words=None, cut=9, r=12, al=.25, sh=NAVY_SHADE, plain=None):
    """Warm white, with the cover's globe small, slanted and staggered, as on the back of every sticker, at the size it has on a sticker lying here x 1.6.
    words: the globes behind them step back. plain=(x0, x1): no globe at all touches that stretch, for lines of text that stand right on the paper."""
    c = s.c; flat, flap = strip_shape(x, y, w, h, r, cut); shadow(s, flat, dy=5, blur=8, alpha=.36, color=sh); c.drawPath(flat, paint(PAPER)); c.save(); c.clipPath(flat, True); g, sx, sy = 6.6, 29, 20.8
    for j in range(-1, int((h + 60) / sy) + 1):
        for i in range(-2, int(w / sx) + 4):
            u, v = x + 3 + i * sx + (j % 2) * sx / 2, y - 1 + j * sy + i * sx * .098 - 14
            if plain and plain[0] < u + g and u - g < plain[1]: continue
            a = al * (.42 if words and words[0] - 4 < u + g and u - g < words[1] + 4 else 1); p = paint(COVER, a, stroke=.75)
            c.drawCircle(u, v, g, p); c.drawOval(skia.Rect.MakeLTRB(u - g * .5, v - g, u + g * .5, v + g), p); c.drawLine(u, v - g, u, v + g, p)
            for f in (-.45, .45): c.drawLine(u - g * .89, v + g * f, u + g * .89, v + g * f, p)
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, 1.2), paint(WHITE)); c.drawPath(flap, skia.Paint(AntiAlias=True, Color=0x55201408, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 2.2))); c.restore()
    c.drawPath(flap, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([skia.Point(x + w - cut / 2, y + cut / 2), skia.Point(x + w - cut, y + cut)], [0xFFC9C0AE, 0xFFF3EEE2, 0xFFFFFFFF], [0, .45, 1]))); s.changed()
