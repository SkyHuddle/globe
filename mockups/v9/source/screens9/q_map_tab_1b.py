"""Map tab 1b: the moment after a pinch. The ball has grown past the screen's edges over North America; the numbers have split into single places."""
from q_map_tab_common import *
if __name__ == '__main__':
    n = seat(fair(TOUCHED)); s = one_glass(globe_screen(TOUCHED)); wheel_button(s); near_chrome(s, n); chrome(s, 0); save(s, OUT + '01b-touched.png')
