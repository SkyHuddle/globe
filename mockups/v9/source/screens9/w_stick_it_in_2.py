"""2: mid-drag, over the page: the space waits under the sticker, the neighbours lean away a little."""
from w_stick_it_in_common import *
if __name__ == '__main__':
    A = load('wall'); _, sx, sy, sw, st = slot(A); mv = {}
    for k, x, y, w, t in A:
        d = math.hypot(x - sx, y - sy)
        if 0 < d < 300: q = 4.5 * (1 - d / 330); mv[k] = ((x - sx) / d * q, (y - sy) / d * q)
    h = ('australia', 339, 668, 100, 8); report(A, mv, [('hand', *h)], skip=('australia',)); s = page(20); space_for(s, *slot(A)); wall(s.c, A, ('australia',), mv); s.changed(); card(s, hole=True, sticker=False)
    say(s, 'Let go to stick it in', 80, 743, 'body', INK, strong=True); say(s, 'Or put it back here', 80, 763, 'caption', INK_2)
    def hand(c): held(c, *h, ((.35, -.20), -30), high=.6); touch(c, 307, 664)
    end7(s, '02-in-your-hand.png', dot=2, over=hand)
