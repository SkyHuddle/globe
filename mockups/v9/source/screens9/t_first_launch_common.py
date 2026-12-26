"""Shared by the first-launch screens of the TABS version (t_first_launch_1 to 6). Same wall, counts and globes as b_first_launch_common,
with a calmer bottom edge: no name is ever cut by the two controls, and the controls stand exactly where the tab bar and plus will stand."""
from b_first_launch_common import *
import b_first_launch_common as F0

OUT = '/mnt/project-files/mockups/v6/first-launch/'; os.makedirs(OUT, exist_ok=True)
PEEK = 765                                               # where the row that peeks out from under the controls starts


def black(s, y0, y1): s.c.drawRect(skia.Rect.MakeLTRB(0, y0, 402, y1), paint(T.BLACK)); s.changed()


def foot(s, right, arrow=True):
    """Search at the left, the way on at the right, in the tab bar's own line (y 791 to 853). The list has sunk to black before its next name begins."""
    fade(s, PEEK - 1, PEEK + 13, 0, 1); black(s, PEEK + 12.6, 874)
    dark_glass(s, 21, 791, 62, 62, tint=.60); dark_glass(s, 95, 791, 286, 62, tint=.60)
    icon(s, 'magnifying-glass', 52, 822, 25, T.WHITE); m = 238 - (10 if arrow else 0); w = text(s, right, m, 829, size=20, align='center', **BIG)
    if arrow: icon(s, 'caret-right', m + w / 2 + 17, 822, 17, T.WHITE)
    s.changed()


def finish(s, name): status_bar(s); home_indicator(s); print(s.save(OUT + name))
