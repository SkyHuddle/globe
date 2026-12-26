"""First launch 7 (v7), search on the wall: "por" finds every country with those letters in its name.  python3 w_first_launch_7.py"""
from w_first_launch_common import *
from w_first_launch_3 import NINE

NAMES10 = NINE + ['Portugal']


def main():
    s = Screen(); g, px = globe(dict(BALL, lat0=26, lon0=-36), [ISO[n] for n in NAMES10], ('IL',)); show(s, px); edge(s, g, w=.8); pin(s, g, 41.88, -87.63)
    tally(s, 10, 1, 1, live=0); y = 390
    field(s, MARGIN, y, CONTENT_W, 'por'); back(s)
    put(s, '2 matches', MARGIN, y + 70, 'caption', TEXT_2); y += 84; w = (CONTENT_W - SIDE) / 2
    name_tile(s, MARGIN, y, w, 'Portugal', EU, True, bold=(0, 3)); name_tile(s, MARGIN + w + SIDE, y, w, 'Singapore', AS, False, bold=(5, 3)); print('tiles end', y + H)
    keyboard(s, 'done'); done(s, '07-search.png')


if __name__ == '__main__': main()
