"""6 Closing: Done pressed. The wheel sinks, the bar and the plus are nearly home, the globe is back at the map's own camera."""
from t_year_wheel_common import *
import b_common as B
LIFT, DROP = 104, 9


def main():
    s = B.globe_screen()
    s.blit(sink(s.snapshot()[..., :3], 700, 874, .45), 0, 0)
    wheel(s, 12, slots(), cy=CY + LIFT, pointer=False, words=0)
    B.wheel_button(s); moving_chrome(s, DROP, glass=.94, icons=.95, labels=.94)
    save(s, '06-closing.png')
main()
