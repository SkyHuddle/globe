"""0: the Passport tab with a sticker waiting. The cover is w_passport_1's, drawn by its own code, so it is the same object;
only the corner of the sticker's paper between its pages, and the words under it, belong to this flow."""
from t_passport_tab_0 import slip, sweep, cover_shape, dark
from w_stick_it_in_common import *
import p4_00_cover as V
def booklet_with_slip(s, x, y, col, frame):
    c = s.c; W, H, D, RO = V.W, V.H, V.D, V.RO; front = cover_shape(x, y); hull = sweep(front, D); c.drawPath(hull, paint(dark(col, .46)))
    leaf = rrect(x + 5, y + .7, W - 5.7, H - 1.4, (2, RO, RO, 3)); edge = T.mix(CREAM, INK, .34); L_ = ((7.0, CREAM), (5.35, edge), (4.85, CREAM), (3.2, edge), (2.7, CREAM))
    for t, k in L_[:3]: c.drawPath(sweep(leaf, t), paint(k))
    slip(s, x + 320, y + H + D + 13, 80, 120, -5)
    for t, k in L_[3:]: c.drawPath(sweep(leaf, t), paint(k))
    c.drawPath(sweep(front, 1.15), paint(dark(col, .46))); c.drawPath(front, paint(col)); c.save(); c.clipPath(front, True); SP = V.SPINE
    c.drawRect(skia.Rect.MakeXYWH(x, y, SP, H), paint(dark(col, .20))); c.drawRect(skia.Rect.MakeXYWH(x + SP - 1, y, 1, H), paint(dark(col, .50))); c.drawRect(skia.Rect.MakeXYWH(x + SP, y, 2 / 3, H), paint(T.mix(col, WHITE, .045))); c.restore(); return hull
if __name__ == '__main__':
    src = open('/home/user/v2/screens9/w_passport_1.py').read(); art, rest = src.split("say(s, 'Tap to open'"); V.booklet = booklet_with_slip; g = {'__name__': 'cover'}; exec(art, g); s, cx = g['s'], g['cx']
    say(s, 'Australia sticker is waiting', cx, 751, 'body', WHITE, 'center', strong=True); say(s, 'Tap the cover to stick it in', cx, 773, 'caption', TEXT_2, 'center'); end7(s, '00-a-sticker-is-waiting.png', dot=2)
