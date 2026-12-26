"""Map tab 5: Australia is new. Filled on the globe, and its sticker waits behind the pink dot on Passport."""
from t_map_tab_common import *
from b_pull_a_pin_common import aus, screen, tokyo, counts, SYDNEY, marker
g, lit = aus(('AUS',)); s = screen(lit, g); tokyo(s); x, y, _ = at(s, *SYDNEY); marker(s, x, y); s.changed()
counts(s, (20, 23, 165), (PINK, T.WHITE, T.WHITE)); wheel_button(s)
W, H = 360, 52; X, Y = 201 - W / 2, FLOAT_BOTTOM - H
nav.dark_glass(s, X, Y, W, H, tint=.62); s.c.drawCircle(X + 20, Y + 26, 5, paint(PINK)); s.changed()
t = 'Australia sticker waiting in your passport'; w = measure(t, size=15, weight='semibold', **SOFT); print('toast text', w, 'room', W - 34 - 28)
nav._seen(s, 'toast', X + 34, Y + 20, w, 12, T.WHITE); text(s, t, X + 34, Y + 31.5, size=15, weight='semibold', **SOFT); icon(s, 'caret-right', X + W - 20, Y + 26, 15, T.WHITE, weight='bold')
chrome(s, 0, dot=2); save(s, OUT + '05-sticker-waiting.png')
