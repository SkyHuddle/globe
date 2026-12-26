"""3: stuck, a little crooked. The space is filled, the dot is gone."""
from w_stick_it_in_common import *
def landed(A, by=-5): return [[k, x, y, w, t + by] if k == 'australia' else [k, x, y, w, t] for k, x, y, w, t in A]
def tag(s, cx=313, cy=195, lines=('First time', 'in Oceania'), tilt=-4):
    c = s.c; w = max(wide(q, 'caption', True) for q in lines) + 20; c.save(); c.translate(cx, cy); c.rotate(tilt); c.drawPath(rrect(-w / 2, -21, w, 42, 12), paint(PINK)); s.changed()
    for i, q in enumerate(lines): f = O3.font(15, 112.5, 700); O3.put(s, q, 0, -4 + 17 * i, f, INK, 'c')
    c.restore(); s.changed()
if __name__ == '__main__':
    A = landed(load('wall')); report(A); s = page(20); tag(s); wall(s.c, A); toast(s, 'Australia is stuck in', action='Undo'); end7(s, '03-stuck.png')
