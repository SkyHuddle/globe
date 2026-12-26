"""Map tab 5: Sydney is in. Australia fills in pink, and the one toast says both things; the dot on Passport is the same pink. (x: the message now offers Add date beside Undo; replaces w_map_tab_5.py)"""
from w_map_tab_common import *
from b_pull_a_pin_common import aus, screen, tokyo, SYDNEY, marker
from u_kit import *
g, lit = aus(('AUS',)); s = screen(lit, g); space(s); tokyo(s); x, y, _ = at(s, *SYDNEY); marker(s, x, y); s.changed()
counts_row(s, (20, 23, 165), colors=(PINK, WHITE, WHITE)); wheel_button(s)
toast(s, 'Sydney added', 'Australia sticker is waiting', ('Add date', 'Undo'))
chrome(s, 0, dot=2, dot_color=PINK); save(s, OUT + '05-sticker-waiting.png')
