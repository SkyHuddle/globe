"""Stick it in yourself, on the shared kit. The wall comes from t_passport_tab_layout's wall.json and is never moved here.
page(n) the open Countries page · space_for(...) a dashed place for a sticker · card(...) the backing paper, a card above the bar · end7(...) chrome and save."""
import sys, json; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
import t_passport_tab_common as B6
from t_passport_tab_common import *
from b_stick_it_in_common import held, touch
import p3_booklet_open as O3
import w_passport_common as PC
from u_kit import *
X, Y, W, H, L, R = 18, 119, 362, 583, 42, 364
OUT7 = '/mnt/project-files/mockups/v7/stick-it-in/'; CARD = (16, 713, 370, 66)
AUS_PAPER = (47, 746, 49, -4)                                  # the sticker (and later its hole) on the paper

def page(n=20, footer=False, finish=False):
    """The open Countries page, taken whole from the passport set (w_passport_common) so the two sets are one book. footer: its pager."""
    keep, cov = PC.pager, PC.cover_button
    try:
        if not footer: PC.pager = lambda *_: None                # a card or a toast stands there instead
        if finish: PC.cover_button = lambda s: (cov(s), done(s))      # before the page, so its shadow never dirties the paper
        s = PC.page7(2)
    finally: PC.pager, PC.cover_button = keep, cov
    figure_line(s, n, 'countries', L, PC.BASE); s.changed(); return s

def space_for(s, k, cx, cy, w, tilt, words=None, q='OC'):
    """The one drawing of a place where a sticker goes, as on the passport set's waiting page: blue dashes, a breath of the continent's colour."""
    c = s.c; p = outline(k, w + 2); c.save(); c.translate(cx, cy); c.rotate(tilt); c.drawPath(p, paint(COL[q], .22)); d = paint(COVER, stroke=1.6); d.setPathEffect(skia.DashPathEffect.Make([5, 4], 0)); c.drawPath(p, d); c.restore(); s.changed()
    if words: say(s, words, cx - 1, cy + 18, 'caption', INK, 'center', strong=True)

def paper_shape(x, y, w, h, r=12, cut=13):
    """The card, its top right corner peeled back along a line, and the peeled piece."""
    q = rrect(x, y, w, h, r); a = skia.Path(); a.moveTo(x + w - cut, y); a.lineTo(x + w + 40, y - 0); a.lineTo(x + w + 40, y - 40); a.lineTo(x + w - cut, y - 40); a.close()
    tri = skia.Path(); tri.moveTo(x + w - cut, y - 1); tri.lineTo(x + w + 1, y - 1); tri.lineTo(x + w + 1, y + cut); tri.close()
    flat = skia.Op(rrect(x, y, w, h, (r, 0, r, r)), tri, skia.PathOp.kDifference_PathOp)
    f = skia.Path(); f.moveTo(x + w - cut, y); f.lineTo(x + w, y + cut); f.quadTo(x + w - cut * .55, y + cut * 1.02, x + w - cut * .92, y + cut * .92); f.quadTo(x + w - cut * 1.02, y + cut * .5, x + w - cut, y); f.close(); return flat, f

def card(s, hole=False, sticker=True):
    """The stickers' own backing paper: a card on the shared margins, standing clear of the book above and the bar below."""
    c = s.c; x, y, w, h = CARD; flat, flap = paper_shape(x, y, w, h); c.drawPath(flat, paint(0xFFEEF2F6)); c.save(); c.clipPath(flat, True)
    for i in range(-2, 12): c.drawLine(x + i * 44 - 20, y + h + 12, x + i * 44 + 50, y - 12, paint(0xFFE0E7EE, stroke=11))
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, 1.2), paint(0xFFFFFFFF)); c.restore()
    c.save(); c.clipPath(flat, True); c.drawPath(flap, skia.Paint(AntiAlias=True, Color=0x55000000, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 3))); c.restore()
    c.drawPath(flap, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([skia.Point(x + w - 6.5, y + 6.5), skia.Point(x + w - 13, y + 13)], [0xFFB9C3CE, 0xFFF4F7FA, 0xFFFFFFFF], [0, .45, 1])))
    ax, ay, aw, at = AUS_PAPER
    if hole:
        p = outline('australia', aw); c.save(); c.translate(ax, ay); c.rotate(at); c.drawPath(p, paint(0xFFD3DCE5)); c.save(); c.clipPath(p, True); q = skia.Path(p); q.offset(0, 1.8); c.drawPath(q, paint(0xFFE3E9EF)); c.restore(); c.drawPath(p, paint(0xFF9FACBA, stroke=1)); c.restore()
    if sticker: stick(c, 'australia', ax, ay, aw, at)
    s.changed()

def done(s):
    """44 high capsule at the right margin, twin of "Cover"."""
    w = wide('Done', 'caption', True) + 36; glass(s, 386 - w, 61, w, 44); s.changed(); say(s, 'Done', 386 - w / 2, 88.4, 'caption', WHITE, 'center', strong=True)

def end7(s, name, dot=None, over=None):
    s.changed(); chrome(s, 2, dot=dot); s.changed()
    if over: over(s.c); s.changed()
    save(s, OUT7 + name)
