"""Store 3: Stick it in yourself. The app's own page of stickers on the navy ground, the place lit as in stick-it-in/02, and the corner bent by that flow's own code. python3 q_store_3b.py"""
import q_stick_it_in_common as SI
from q_stick_it_in_2 import under
SCR = '/home/user/v2/out/v9/app-store/'                       # q_store_common comes in only after the screen is drawn: it swaps in larger sticker pictures, and the lit place would be measured wrongly
def screen():
    """stick-it-in 02 without its small sticker in the air: the large one takes its place."""
    f = 'in-your-hand-empty-v9.png'
    keep = under.__globals__['card']; under.__globals__['card'] = lambda *a, **k: None      # no paper strip: under the large sticker only a grey crumb of it would show
    try: SI.end8(under(), f, dot=2, folder=SCR)
    finally: under.__globals__['card'] = keep
    return SCR + f
AT = (22, 225, 386)                                          # larger than in the other pictures: the phone runs off the foot, so the page of stickers is nearly as wide as the picture
if __name__ == '__main__':
    f = screen(); from q_store_common import *
    s = page(COL['OC'], ('Stick it in', 'yourself.')); pt, z = phone(s, f, at=AT)
    SI.held(s.c, 'australia', 196, 566, 332, -7, fold=(.245, -.17, -30), high=1.25, r=.095, stop=150); s.changed(); done(s, '03-stick-it-in-yourself.png')
