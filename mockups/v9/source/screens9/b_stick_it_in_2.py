"""2 of 5: mid-drag. The sticker is in the air, its empty cut is on the tray, the neighbours lean away, a faint outline shows the landing."""
from b_stick_it_in_common import *
if __name__ == '__main__':
    W = load('wall'); _, sx, sy, sw, _ = slot(W); mv = {}
    for k, x, y, w, t in W:
        d = math.hypot(x - sx, y - sy)
        if 0 < d < 330: q = 4.8 * (1 - d / 360); mv[k] = ((x - sx) / d * q, (y - sy) / d * q)
    print(mv); s = page(19); wall(s.c, W, ('australia',), mv); landing(s.c, 'australia', sx, sy, sw, -5); tray(s, sticker=False)
    for i, w in enumerate(('Let go', 'to stick it')): put(s, w, 160, 790 + 21 * i, font(18, 108, 750), INK, hang=0 if i == 0 else .5)
    top_bar(s); s.changed(); held(s.c, 'australia', 318, 731, 116, 6, ((.405, -.15), -24)); touch(s.c, 298, 771); end5(s, '02-in-your-hand.png', True)
