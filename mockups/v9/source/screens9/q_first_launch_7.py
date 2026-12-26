"""First launch 7, search on the wall: the shared field, Done beside it, matches as the wall's own rows. Portugal has just been ticked: a small country, so the ball comes closer."""
from q_first_launch_common import *
from q_first_launch_3 import NINE

CAM = dict(cx=603, cy=1214, radius=800, lat0=14, lon0=-14, roll_deg=0)      # Portugal is small: the ball comes closer, so that you see its colour land

if __name__ == '__main__':
    N = NINE + ['Portugal']; s = Screen(); g, px = globe(CAM, [ISO[n] for n in N], ('IL',)); show(s, px); land(s, g, 'PRT', EU, wide_=1.3, lift=.16, glow=1., hills=(.98, 1.05)); sink(s, 330, 384); cover(s, 383.6, 874)
    tally(s, 10, 1, 1, live=0, col=EU); y = 398; x1 = done_button(s, y)
    search_field(s, MARGIN, y, x1 - 8 - MARGIN, 'por', active=True)
    y += 58; pick_row(s, y, 'Portugal', EU, True, match=(0, 3)); pick_row(s, y + LINE, 'Singapore', AS, False, match=(5, 3))
    keyboard(s); done(s, '07-search.png')
