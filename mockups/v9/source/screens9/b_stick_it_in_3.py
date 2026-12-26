"""3 of 5: stuck, a little crooked. 19 is 20, and the pink says why."""
from b_stick_it_in_common import *
def count_changed(s, a='2', b='0', why='First time in Oceania'):
    c = s.c; f = font(68, 90, 800); w = ink_bounds(a + b, f).width(); c.save(); c.translate(L + w / 2, 207); c.rotate(-1.6); c.drawPath(rrect(-w / 2 - 8, -11, w + 11, 22, 3), paint(PINK)); c.restore()      # a marker stroke behind the new number
    big_count(s, int(a + b)); g = font(14, 104, 750); x = L + w + 9; tw_ = ink_bounds(why, g).width(); c.drawPath(rrect(x, 169, tw_ + 18, 23, 7), paint(PINK)); put(s, why, x + 9, 180.5 + 14 * CAP / 2, g, INK); ratio('pink', INK, PINK)
def landed(W, tilt=-9, w=None): return [[k, x, y, w or ww, tilt] if k == 'australia' else [k, x, y, ww, t] for k, x, y, ww, t in W]
if __name__ == '__main__':
    W = landed(load('wall')); s = page(); count_changed(s); wall(s.c, W, ('australia',)); a = slot(W); c = s.c
    stick(c, *a); top_bar(s); s.changed(); capsule_btn(s, 'Undo', ic='arrow-counter-clockwise'); end5(s, '03-stuck.png')
