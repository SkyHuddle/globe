"""Map tab 5: Sydney has landed. The ball has turned to Australia, which is now the 20th country; its sticker shows in the message, on the Passport's backing paper (q_sticker_toast). A new city in a country you already have keeps the plain dark message."""
import q_air                                                 # more air after a figure that ends in 1
import q_globe
from y_pull_a_pin_common import *
from q_map_tab_common import *
from q_globe import *
from q_sticker_toast import sticker_toast
CAM = dict(cx=603, cy=1400, radius=940, lat0=-15, lon0=137, roll_deg=0)
if __name__ == '__main__':
    s = globe_screen(CAM, counts=None, markers=None, visited=VISITED + ('AUS',)); tokyo(s); x, y, _ = at(s, *SYDNEY)
    put(s, 'Sydney', x - 13, y - 12, 'caption', INK, 'right', strong=True); marker(s, x, y, 30); fade_globe(s, 690, 780); counts_row(s, (20, 23, 165), colors=(PINK, WHITE, PINK)); wheel_button(s)
    sticker_toast(s, 'australia', 'Sydney added', 'Australia sticker is waiting', ('Add date', 'Undo')); chrome(s, 0, dot=2, dot_color=PINK); save(s, OUT + '05-sticker-waiting.png')
