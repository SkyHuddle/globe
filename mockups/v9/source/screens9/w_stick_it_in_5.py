"""5a: day one, nineteen stuck in for you, one plain message. 5b: more than twenty, the page scrolls inside the book."""
from w_stick_it_in_common import *
def day_one():
    A = load('wall'); report(A, skip=('australia',)); s = page(19); wall(s.c, A, ('australia',)); [say(s, q, 331, 630 + 19 * i, 'caption', 0xFF5E584B, 'center') for i, q in enumerate(('Hold any', 'sticker to', 'move it'))]; toast(s, 'We stuck 19 stickers in for you'); end7(s, '05a-day-one.png')
def many():
    A = [[k, x, 276.5 + (y - 276.5) * 1.155, w, t] for k, x, y, w, t in load('wall')]; report(A); s = page(32, footer=True); c = s.c; c.save(); c.clipPath(rrect(18, 119, 362, 583, (4, 14, 14, 4)), True); wall(c, A)
    c.drawRect(skia.Rect.MakeLTRB(28, 676, 380, 702), paint(shader=linear(0, 676, 0, 702, [T.rgba(CREAM, 0), T.rgba(CREAM, .5), CREAM], [0, .55, 1]))); c.restore()
    c.drawPath(rrect(376.4, 232, 2.4, 278, 1.2), paint(INK, .42)); s.changed(); end7(s, '05b-more-than-twenty.png')
if __name__ == '__main__': {'a': day_one, 'b': many}[sys.argv[1]]()
