"""PROPOSAL for map-tab/05-sticker-waiting: the message is the Passport's own backing paper with the Australia sticker on it. p_globe_sticker.py out.png [lit]"""
import sys; sys.dont_write_bytecode = True
LIT = 'lit' in sys.argv
if LIT: import p_globe_use
import q_globe as _G; _G.CACHE = '/tmp/globe/cache/'
import q_stick_it_in_common as ST                              # first: the globe's own names win below
from q_map_tab_5 import *


def paper_toast(s, title, sub, actions, sticker=('australia', 62.5, 727, 80, -5), h=100, cut=11, tx=114):
    """The toast's box (x 16..386, bottom y 779), made of the stickers' backing paper: striped, its top right corner turned up; the sticker with one corner already lifting;
    the words; the two actions stacked at the right as in every toast, 'Add date' leading in ink."""
    c = s.c; x, w = MARGIN, CONTENT_W; y = FLOAT_BOTTOM - h; flat, flap = ST.Y.paper_shape(x, y, w, h, r=RADIUS.toast * .72, cut=cut)
    c.save(); c.clipPath(flat, skia.ClipOp.kDifference, True)
    for dy, b, a in ((2, 3, .34), (9, 16, .40)): p = skia.Path(flat); p.offset(0, dy); c.drawPath(p, paint(0xFF020812, a, blur=b))
    c.restore(); c.drawPath(flat, paint(0xFFEEF2F6)); c.save(); c.clipPath(flat, True)
    for i in range(-3, 12): c.drawLine(x + i * 44 - 20, y + h + 12, x + i * 44 + 50 + 28, y - 12, paint(0xFFE3E9F0, stroke=13))
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, 1.2), paint(WHITE)); c.drawPath(flap, skia.Paint(AntiAlias=True, Color=0x55000000, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 2.2))); c.restore()
    c.drawPath(flap, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([skia.Point(x + w - cut / 2, y + cut / 2), skia.Point(x + w - cut, y + cut)], [0xFFB9C3CE, 0xFFF4F7FA, WHITE], [0, .45, 1]))); s.changed()
    pw = max(wide(a, 'caption', True) for a in actions) + 28; r = x + w - 10; edge = r - pw - 8
    for i, (a, yy) in enumerate(zip(actions, (y + 10, y + h - 10 - 36))):
        c.drawPath(capsule(r - pw, yy, pw, 36), paint(INK) if i == 0 else paint(INK, .10)); s.changed(); put(s, a, r - pw / 2, yy + 23.4, 'caption', WHITE if i == 0 else INK, 'center', strong=True)
    lines = [(title, 'body', INK, True)] + [(q, 'caption', INK_2, False) for q in sub]; b = y + h / 2 - (len(lines) - 1) * 10 + 5.6
    for i, (q, st, col, bold) in enumerate(lines):
        put(s, q, tx, b + (0 if i == 0 else 21.5 + (i - 1) * 19), st, col, strong=bold); print('  ', q, 'ends', round(tx + wide(q, st, bold), 1), 'room to', round(edge, 1))
    ST.held(c, *sticker, fold=ST.CARD_FOLD, high=0, r=.085, stop=146); s.changed(); return x, y, w, h


if __name__ == '__main__':
    s = globe_screen(CAM, counts=None, markers=None, visited=VISITED + ('AUS',)); tokyo(s); x, y, _ = at(s, *SYDNEY)
    put(s, 'Sydney', x - 13, y - 12, 'caption', INK, 'right', strong=True); marker(s, x, y, 30); fade_globe(s, 690, 780); counts_row(s, (20, 23, 165), colors=(PINK, WHITE, PINK)); wheel_button(s)
    paper_toast(s, 'Sydney added', ('Australia sticker', 'is waiting'), ('Add date', 'Undo')); chrome(s, 0, dot=2, dot_color=PINK); save(s, [v for v in sys.argv if v.endswith('.png')][0])
