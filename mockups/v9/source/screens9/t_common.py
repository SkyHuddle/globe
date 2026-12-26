"""Shared chrome of the TABS version of the six ideas (tab bar back). Import it, do not edit it.

    import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
    from t_common import *        # everything from b_common (globe_screen, at, drop, wheel_button, plus_button, passport_button, save, kit...) plus:

  tab_bar(s, selected=0, dot=None)   the three-place dark glass bar. 0 Map, 1 Places, 2 Passport. dot=2 puts a small
                                     Oceania-pink dot on that tab's icon (a sticker is waiting in the passport).
  add_button(s)                      the round dark glass plus at the right of the bar (home position).
  chrome(s, selected=0, dot=None, add=True)   tab_bar + add_button in one call. Draw everything behind them first.
  home(camera=None, **kw)            globe_screen(...) + wheel_button: the Map tab's content, WITHOUT bar and plus
                                     (so you can draw sheets or toasts under the chrome, then call chrome(s, 0)).

GEOMETRY, in points (402 x 874)
  Tab bar:     x 21 to 287, y 791 to 853 (62 high). Three equal places; labels 11 pt.
  Add button:  circle, top-left (319, 791), diameter 62, centre (350, 822).
  Anything that floats above the bar (toast, small sheet, hint) ends at y 779 or higher (12 pt gap).
  Home indicator y 861. Wheel button centre (364, 152), d 44. Counts row: baseline 98, words 118.
  Do NOT use b_common.sheet() for structure in this version: the app has tabs, not one sheet. A sheet is only a
  temporary thing (add a place, a tapped country) and you draw it yourself with kit.nav.glass_sheet / dark_glass.
"""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
from b_common import *
from b_common import save, at, drop, globe_screen, wheel_button, plus_button, passport_button, CAMERA, HALF_CAMERA
from kit import nav3
from kit.nav3 import BAR3, ADD
from kit.nav4 import add_button4

BAR = BAR3                      # (21, 791, 266, 62)
ADD_C = (ADD[0] + ADD[2] / 2, ADD[1] + ADD[2] / 2)   # (350, 822)
FLOAT_BOTTOM = 779
PINK = 0xFFFF7AB8


def tab_bar(s, selected=0, dot=None):
    """Same glass bar as kit.nav3.tab_bar3, with 11 pt labels (the floor for text in this app)."""
    from kit.nav import dark_glass, SOFT, _seen
    from kit.canvas import capsule
    x, y, w, h = BAR; dark_glass(s, x, y, w, h); step = (w - 8) / 3
    s.c.drawPath(capsule(x + 4 + step * selected, y + 4, step, h - 8), paint(T.WHITE, .19)); s.changed()
    for i, (label, name, size) in enumerate(nav3.TABS3):
        cx = x + 4 + step * (i + .5); col = T.WHITE if i == selected else SOFT
        _seen(s, label, cx - 26, y + 40, 52, 12, col)
        icon(s, name, cx, y + 22.6, size - 1, col, weight='fill')
        text(s, label, cx, y + 49.6, size=11, weight='semibold', color=col, align='center', tracking_em=.004)
    if dot is not None:
        cx = x + 4 + step * (dot + .5)
        s.c.drawCircle(cx + 13, y + 12, 5.6, paint(0xFF14110A)); s.c.drawCircle(cx + 13, y + 12, 4.2, paint(PINK)); s.changed()


def add_button(s):
    add_button4(s)


def chrome(s, selected=0, dot=None, add=True):
    tab_bar(s, selected, dot)
    if add: add_button(s)


def home(camera=None, **kw):
    s = globe_screen(camera, **kw); wheel_button(s); return s


if __name__ == '__main__':
    s = home(); chrome(s, 0); save(s, '/home/user/v2/out/v6/test-home.png')
    s = home(); chrome(s, 0, dot=2); save(s, '/home/user/v2/out/v6/test-home-dot.png')
