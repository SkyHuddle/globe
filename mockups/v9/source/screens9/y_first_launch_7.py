"""First launch 7, search on the wall: the shared field, Done beside it (your ticks are already kept), matches as the wall's own rows."""
from y_first_launch_common import *
from y_first_launch_3 import NINE

if __name__ == '__main__':
    N = NINE + ['Portugal']; s = Screen(); g, px = globe(dict(BALL, lat0=26, lon0=-36), [ISO[n] for n in N], ('IL',)); show(s, px); edge(s, g, w=.8); pin(s, g, 41.88, -87.63)
    tally(s, 10, 1, 1, live=0); y = 398; x1 = done_button(s, y)
    search_field(s, MARGIN, y, x1 - 8 - MARGIN, 'por', active=True)
    y += 58; pick_row(s, y, 'Portugal', EU, True, match=(0, 3)); pick_row(s, y + LINE, 'Singapore', AS, False, match=(5, 3)); print('rows end', y + LINE + H)
    keyboard(s); done(s, '07-search.png')
