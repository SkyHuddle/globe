"""The waiting strip on the paper the stickers themselves are backed with: warm white, small cobalt globes."""
import p_book_kit as BK
from p_book_kit import *
import q_stick_it_in_common as SC, y_stick_it_in_common as Y6
from q_stick_it_in_common import CARD, CARD_FOLD, CARD_ST, CUT, PAPER_BACK, held, stick, big, _back
import q_stick_it_in_1 as ONE
WARM = 0xFF000000 | PAPER_BACK[0] << 16 | PAPER_BACK[1] << 8 | PAPER_BACK[2]
def globes(c, x, y, w, h, words=None, r=6.6, sx=29, sy=20.8, al=.25):
    """The same mark, slant and stagger as _back() draws on a sticker, at the size it has on the sticker lying here x 1.6. Lighter where the words stand."""
    for j in range(-1, 5):
        for i in range(-2, 16):
            u, v = x + 3 + i * sx + (j % 2) * sx / 2, y - 1 + j * sy + i * sx * .098 - 14; a = al
            if words and words[0] - 4 < u + r and u - r < words[1] + 4: a = al * .42
            p = paint(COVER, a, stroke=.75); c.drawCircle(u, v, r, p); c.drawOval(skia.Rect.MakeLTRB(u - r * .5, v - r, u + r * .5, v + r), p); c.drawLine(u, v - r, u, v + r, p)
            for f in (-.45, .45): c.drawLine(u - r * .89, v + r * f, u + r * .89, v + r * f, p)
def card9(s, title, sub, tx=88, button='Stick it for me', stickers=(('australia', *CARD_ST[1:]),), hole=None, fold=CARD_FOLD):
    under, top = stickers[:-1], stickers[-1] if stickers else None
    c = s.c; x, y, w, h = CARD; flat, flap = Y6.paper_shape(x, y, w, h, cut=CUT); shadow(s, flat, dy=5, blur=8, alpha=.36, color=BK.C['shade']); c.drawPath(flat, paint(WARM)); c.save(); c.clipPath(flat, True)
    globes(c, x, y, w, h, (tx, tx + max(wide(title, 'caption', True), wide(sub, 'caption')))); c.drawRect(skia.Rect.MakeXYWH(x, y, w, 1.2), paint(0xFFFFFFFF)); c.drawPath(flap, skia.Paint(AntiAlias=True, Color=0x55201408, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 2.2))); c.restore()
    c.drawPath(flap, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([skia.Point(x + w - CUT / 2, y + CUT / 2), skia.Point(x + w - CUT, y + CUT)], [0xFFC9C0AE, 0xFFF3EEE2, 0xFFFFFFFF], [0, .45, 1])))
    for q in under: stick(c, *q)
    s.changed(); m = y + h / 2; say(s, title, tx, m - 4.6, 'caption', INK, strong=True); say(s, sub, tx, m + 15.4, 'caption', INK_2)
    if button: g = (h - HEIGHT.button) / 2; bw = wide(button, 'body', True) + 33; primary_button(s, button, x + w - g - bw, y + g, bw, on='paper')
    if top: held(s.c, *top, fold=fold, high=0, r=.085, stop=146); s.changed()
if __name__ == '__main__':
    use('navy'); ONE.card = card9; done(ONE.arrives(), 'after-06-a-country-is-waiting.png', dot=2)
