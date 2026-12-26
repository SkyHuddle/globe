"""4 of 5: moving a sticker later. Peru is up; everything else stays where it is."""
from b_stick_it_in_common import *
from b_stick_it_in_3 import landed
if __name__ == '__main__':
    W = landed(load('wall')); s = page(20); hint(s, ('Hold a sticker', 'to move it')); wall(s.c, W, ('peru',)); p = slot(W, 'peru')
    q = outline('peru', p[3]); c = s.c; c.save(); c.translate(p[1], p[2]); c.rotate(p[4]); c.drawPath(q, paint(INK, .05)); c.drawPath(q, paint(INK, .16, stroke=1)); c.restore()      # where it was: paper, a little cleaner
    top_bar(s); s.changed(); x = capsule_btn(s, 'Done'); round_btn(s, 'arrow-counter-clockwise', x - 30, 85); held(c, 'peru', 262, 398, 122, -7, ((.40, .34), 42)); touch(c, 246, 432); end5(s, '04-move-it-later.png')
