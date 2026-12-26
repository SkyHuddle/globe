"""Stick it in yourself, final pass. Page, header, "Cover" button and page turner are the passport set's own code (y_passport_common); the wall is its wall.json.
page(n) the open Countries page · space_for(...) a dashed place for a sticker · card(...) the stickers' paper, above the bar · end7(...) chrome and save."""
import sys, json; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
from functools import lru_cache
import c_passport_common as K0, b_stick_it_in_common as B0
from y_stick_it_in_plain import plain, PLAIN
_drawn = K0.body                                              # b_ has already put its own there; the plain stickers join the same cache format
@lru_cache(None)
def _body(k):
    if k not in PLAIN: return _drawn(k)
    import skia, numpy as np
    a = skia.Image.open(plain(k)).toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType).copy(); al = a[..., 3].astype(np.float32); a[..., 3] = (np.clip((al - 190) / 55, 0, 1) * 255).astype(np.uint8)
    return skia.Image.fromarray(np.ascontiguousarray(a), colorType=skia.kRGBA_8888_ColorType).withDefaultMipmaps()
K0.body = B0.body = _body
from t_passport_tab_common import *
from b_stick_it_in_common import held
import y_passport_common as PC
from u_kit import *
X, Y, W, H, L, R = PC.PX0, PC.PY0, PC.PW, PC.PH, PC.L, PC.R; SOFT = PC.SOFT
OUT7 = '/mnt/project-files/mockups/v7/stick-it-in/'
CARD = (16, 717, 370, 62)                                     # 10 clear of the book, 12 clear of the bar, as high as the bar
ON_PAPER = (48, 747, 49, -4)                                  # one sticker (and later its hole) on the paper
PITCH = 92                                                    # from row to row; the sixth row and the scrolled page use it

def page(n=20, footer=False, bare=False):
    """footer: its page turner. bare: a sticker is in the air, so no "Cover" either."""
    keep, cov = PC.pager, PC.cover_button
    try:
        if not footer: PC.pager = lambda *_: None               # a card or a message stands there instead
        if bare: PC.cover_button = lambda s: None
        s = PC.page7(2)
    finally: PC.pager, PC.cover_button = keep, cov
    figure_line(s, n, 'countries', L, PC.BASE); s.changed(); return s

def wall20(): return load('wall')
def wall22():
    """Twenty-two: a sixth row begins, the page scrolls and stands at its end. The first row has gone up under the count."""
    A = [[k, x, y - PITCH, w, t] for k, x, y, w, t in load('wall') if y > 300]; return [['new_zealand', 74, 641, 84, -5], ['ireland', 174, 639, 82, 4]] + A

def scrolled(s, draw, thumb, top=False, foot=False):
    """Draw into the page's window; stickers fade out where they leave it. thumb: (y, height) of the scroll mark, on the page's outer edge."""
    c = s.c; c.save(); c.clipPath(rrect(X, Y, W, H, (4, 14, 14, 4)), True)
    if top: c.clipRect(skia.Rect.MakeLTRB(X, 222, X + W, Y + H))
    draw(); f = lambda y0, y1, cs: c.drawRect(skia.Rect.MakeLTRB(28, min(y0, y1), 380, max(y0, y1)), paint(shader=linear(0, y0, 0, y1, cs, [0, .45, 1])))
    if foot: f(676, 702, [T.rgba(CREAM, 0), T.rgba(CREAM, .5), CREAM])
    c.restore(); c.drawPath(rrect(377.1, thumb[0], 2.4, thumb[1], 1.2), paint(INK, .5)); s.changed()

def space_for(s, k, cx, cy, w, tilt, words=None, q='OC', up=0, dx=1):
    """The one drawing of a place where a sticker goes: blue dashes, a breath of the continent's colour, the name (12 pt) on one or two lines, 8 or more clear of the dashes."""
    c = s.c; p = outline(k, w + 2); c.save(); c.translate(cx, cy); c.rotate(tilt); c.drawPath(p, paint(COL[q], .22)); d = paint(COVER, stroke=1.6); d.setPathEffect(skia.DashPathEffect.Make([5, 4], 0)); c.drawPath(p, d); c.restore(); s.changed()
    if words:
        rows = words if isinstance(words, tuple) else (words,); y = cy - up + (22 if len(rows) == 1 else 6)
        for i, t in enumerate(rows): say(s, t, cx + dx, y + 15 * i, 'label', INK, 'center')
        e = np.array([(q.x(), q.y()) for q in p.getPoints(p.countPoints())]); r = np.radians(tilt); e = e @ np.array([[np.cos(r), np.sin(r)], [-np.sin(r), np.cos(r)]]) + (cx, cy); gap = []
        for i, t in enumerate(rows): h = wide(t, 'label') / 2; b = y + 15 * i; d = np.hypot(np.maximum(abs(e[:, 0] - cx - dx) - h, 0), np.maximum(np.maximum(b - 8.8 - e[:, 1], e[:, 1] - b), 0)); gap.append(round(float(d.min()), 1))
        print('   name to dashes', rows, gap)

def paper_shape(x, y, w, h, r=12, cut=13):
    """The card, its top right corner peeled back along a line, and the peeled piece."""
    tri = skia.Path(); tri.moveTo(x + w - cut, y - 1); tri.lineTo(x + w + 1, y - 1); tri.lineTo(x + w + 1, y + cut); tri.close()
    flat = skia.Op(rrect(x, y, w, h, (r, 0, r, r)), tri, skia.PathOp.kDifference_PathOp)
    f = skia.Path(); f.moveTo(x + w - cut, y); f.lineTo(x + w, y + cut); f.quadTo(x + w - cut * .55, y + cut * 1.02, x + w - cut * .92, y + cut * .92); f.quadTo(x + w - cut * 1.02, y + cut * .5, x + w - cut, y); f.close(); return flat, f

def card(s, title, sub, tx=82, button='Stick it for me', stickers=(('australia', *ON_PAPER),), hole=None):
    """The stickers' own backing paper: the sticker, two lines, one button. title and sub share one size, so every card reads the same."""
    c = s.c; x, y, w, h = CARD; flat, flap = paper_shape(x, y, w, h); c.drawPath(flat, paint(0xFFEEF2F6)); c.save(); c.clipPath(flat, True)
    for i in range(-2, 12): c.drawLine(x + i * 44 - 20, y + h + 12, x + i * 44 + 50, y - 12, paint(0xFFE3E9F0, stroke=11))
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, 1.2), paint(0xFFFFFFFF)); c.restore()
    c.save(); c.clipPath(flat, True); c.drawPath(flap, skia.Paint(AntiAlias=True, Color=0x55000000, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 3))); c.restore()
    c.drawPath(flap, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([skia.Point(x + w - 6.5, y + 6.5), skia.Point(x + w - 13, y + 13)], [0xFFB9C3CE, 0xFFF4F7FA, 0xFFFFFFFF], [0, .45, 1])))
    if hole:
        k, ax, ay, aw, at = hole; p = outline(k, aw); c.save(); c.translate(ax, ay); c.rotate(at); c.drawPath(p, paint(0xFFD3DCE5)); c.save(); c.clipPath(p, True); q = skia.Path(p); q.offset(0, 1.8); c.drawPath(q, paint(0xFFE3E9EF)); c.restore(); c.drawPath(p, paint(0xFF9FACBA, stroke=1)); c.restore()
    for q in stickers: stick(c, *q)
    s.changed(); m = y + h / 2
    say(s, title, tx, m - 4.6, 'caption', INK, strong=True); say(s, sub, tx, m + 15.4, 'caption', INK if sub == 'stickers' else INK_2, strong=sub == 'stickers')
    if button: bw = wide(button, 'body', True) + 33; bx = x + w - 6 - bw; primary_button(s, button, bx, y + 6, bw, on='paper'); print('   words end', round(tx + max(wide(title, 'caption', True), wide(sub, 'caption')), 1), 'button from', round(bx, 1))

def touch(c, x, y, r=21):
    """Where the finger is: a clear ring, light enough to see the sticker through."""
    c.drawCircle(x, y + 2, r + 1, skia.Paint(AntiAlias=True, Color=0x30000000, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 5)))
    c.drawCircle(x, y, r, paint(0x3DFFFFFF)); c.drawCircle(x, y, r - 1, paint(0xF2FFFFFF, stroke=2)); c.drawCircle(x, y, r + .6, paint(0x4014110A, stroke=1))

def end7(s, name, dot=None, over=None, dot_color=PINK):
    s.changed(); chrome(s, 2, dot=dot, dot_color=dot_color); s.changed()
    if over: over(s.c); s.changed()
    status_bar(s); home_indicator(s); print(s.save(OUT7 + name))
