"""4: moving a sticker later. Peru is up; everything else stays where it is."""
from t_passport_tab_common import *
from t_passport_tab_3 import landed
if __name__ == '__main__':
    W = landed(load('wall')); h = ('peru', 318, 316, 96, 7); report(W, extra=[('hand', *h)], skip=('peru',)); s = page(20); hint(s, ('Hold a sticker', 'to move it')); p = slot(W, 'peru'); c = s.c
    q = outline('peru', p[3]); c.save(); c.translate(p[1], p[2]); c.rotate(p[4]); c.drawPath(q, paint(INK, .07)); c.drawPath(q, paint(INK, .34, stroke=1)); c.restore(); wall(c, W, ('peru',))
    top_bar(s); s.changed(); x = capsule_btn(s, 'Done'); round_btn(s, 'arrow-counter-clockwise', x - 30, 85)
    def hand(c): held(c, *h, ((.34, -.24), -36)); touch(c, 302, 312)
    end6(s, '04-move-it-later.png', over=hand)
