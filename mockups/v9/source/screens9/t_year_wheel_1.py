"""1 Opening: the clock pressed, the tab bar and the plus on their way down, the wheel coming up behind them. Still today."""
from t_year_wheel_common import *
import b_common as B
from kit.icons import icon
LIFT, DROP = 62, 27                       # pt the wheel still has to rise; pt the bar has already fallen


def main():
    s = B.globe_screen()
    s.blit(sink(s.snapshot()[..., :3], 640, 860, .30), 0, 0)
    wheel(s, 12, slots(), cy=CY + LIFT, pointer=False, words=30)
    moving_chrome(s, DROP, glass=.72, icons=.55, labels=0)                   # the words go first, then the icons, then the glass
    x, y = B.WHEEL                          # pressed: lit, and a touch smaller than at rest
    s.c.drawCircle(x, y, 27, paint(T.WHITE, .26)); s.c.drawCircle(x, y, 20.5, paint(T.WHITE)); s.changed(); icon(s, 'clock-counter-clockwise', x, y, 22.5, INK, weight='bold')
    s.changed(); save(s, '01-opening.png')
main()
