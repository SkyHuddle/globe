"""3: stuck, a little crooked. 19 is 20, and the pink says why."""
from t_passport_tab_common import *
from b_stick_it_in_3 import count_changed
def landed(W, by=-4): return [[k, x, y, w, t + by] if k == 'australia' else [k, x, y, w, t] for k, x, y, w, t in W]
if __name__ == '__main__':
    W = landed(load('wall')); report(W); s = page(); count_changed(s); wall(s.c, W); top_bar(s); s.changed(); capsule_btn(s, 'Undo', ic='arrow-counter-clockwise'); end6(s, '03-stuck.png')
