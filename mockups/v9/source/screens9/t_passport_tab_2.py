"""2: mid-drag. The empty cut on the paper, the wall leaning away, the landing outline, the sticker above everything."""
from t_passport_tab_common import *
if __name__ == '__main__':
    W = load('wall'); _, sx, sy, sw, st = slot(W); mv = {}
    for k, x, y, w, t in W:
        d = math.hypot(x - sx, y - sy)
        if 0 < d < 300: q = 4.5 * (1 - d / 330); mv[k] = ((x - sx) / d * q, (y - sy) / d * q)
    h = ('australia', 322, 716, 104, 7); report(W, mv, [('hand', *h)], skip=('australia',)); s = page(19); wall(s.c, W, ('australia',), mv); landing(s.c, 'australia', sx, sy, sw, st); tray(s, cx=56, cy=745, w=67, tilt=-4, sticker=False)
    f = font(17, 104, 750); put(s, 'Let go', 112, 740, f, INK, hang=0); put(s, 'to stick it', 112, 761, f, INK, hang=.5); top_bar(s)
    def hand(c): held(c, *h, ((.35, -.20), -30)); touch(c, 300, 722)
    end6(s, '02-in-your-hand.png', True, over=hand)
