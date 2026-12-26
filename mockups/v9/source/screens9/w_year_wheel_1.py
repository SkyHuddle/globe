"""1 Opening: the clock pressed. It opens out and says where you are going; the wheel comes up IN FRONT of the bar and pushes it down. Still today."""
from w_year_wheel_common import *
LIFT, DROP = 130, 13


def main():
    s = globe_screen(); a = s.snapshot()[..., :3]; s.blit(np.maximum(sink(a, 650, 850, .25), np.uint8([11, 12, 14])), 0, 0)
    bar(s, DROP, icons=.9, words=0)
    wheel(s, 12, slots(), cy=CY + LIFT)
    t = 'Your years'; w = wide(t, 'caption', True) + 62; x = RIGHT - w; y = 130       # the pressed button: the same height and right edge, grown to the left
    s.c.drawPath(capsule(x, y, w, 44), paint(WHITE)); s.changed(); put(s, t, x + 20, y + 27.4, 'caption', INK, strong=True); icon(s, 'clock-counter-clockwise', 364, 152, 21, INK, weight='bold')
    s.changed(); done(s, '01-opening.png')
main()
