"""0: the Passport tab with a sticker waiting. The cover is y_passport_1's, drawn by its own code, so it is the same object;
only the real sticker looking out of the top of the closed pages, and the words under the book, belong to this flow."""
from t_passport_tab_0 import sweep, cover_shape, dark
from y_stick_it_in_common import *
import p4_00_cover as V
PEEK = ('australia', 262, 133, 104, 5)
def booklet_with_sticker(s, x, y, col, frame):
    c = s.c; W, H, D, RO = V.W, V.H, V.D, V.RO; front = cover_shape(x, y); hull = sweep(front, D); c.drawPath(hull, paint(dark(col, .46)))
    leaf = rrect(x + 5, y + .7, W - 5.7, H - 1.4, (2, RO, RO, 3)); edge = T.mix(CREAM, INK, .34); L_ = ((7.0, CREAM), (5.35, edge), (4.85, CREAM), (3.2, edge), (2.7, CREAM))
    for t, k in L_: c.drawPath(sweep(leaf, t), paint(k))
    c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, 402, y + 40)); stick(c, *PEEK); c.drawRect(skia.Rect.MakeLTRB(180, y - 9, 330, y), paint(shader=linear(0, y - 9, 0, y, [T.rgba(INK, 0), T.rgba(INK, 0)]))); c.restore()
    c.drawPath(sweep(front, 1.15), paint(dark(col, .46))); c.drawPath(front, paint(col)); c.save(); c.clipPath(front, True); SP = V.SPINE
    c.drawRect(skia.Rect.MakeXYWH(x, y, SP, H), paint(dark(col, .20))); c.drawRect(skia.Rect.MakeXYWH(x + SP - 1, y, 1, H), paint(dark(col, .50))); c.drawRect(skia.Rect.MakeXYWH(x + SP, y, 2 / 3, H), paint(T.mix(col, WHITE, .045))); c.restore(); return hull
if __name__ == '__main__':
    src = open('/home/user/v2/screens9/y_passport_1.py').read(); art, rest = src.split("say(s, 'Tap to open'"); V.booklet = booklet_with_sticker; g = {'__name__': 'cover'}; exec(art, g); s = g['s']
    say(s, 'Australia sticker is waiting', 201, 742, 'body', WHITE, 'center', strong=True); say(s, 'Tap to stick it in', 201, 765, 'caption', TEXT_2, 'center'); end7(s, '00-a-sticker-is-waiting.png', dot=2)
