"""The passport as one set (v7): shared frame, pager, "Cover" button and wall. Import this only; it ends with the shared kit.
put() = the kit's scale (say). art_put() = the booklet module's own, for the map's codes."""
import sys, json, math; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9']
from t_passport_tab_common import *
import t_passport_tab_common as TP
from passport.data import VISITS
art_put, art_font = TP.put, TP.font
from u_kit import *
OUT7 = '/mnt/project-files/mockups/v7/passport/'
PX0, PY0, PW, PH = 18, 119, 362, 583; L, R = 42, 364          # the page, and its text column
SOFT = 0xFF5E584B; NAMES3 = ('Overview', 'Countries', 'United States'); BASE = 211      # every page's big count stands on this line
OUTER = (10, 114, 393, 707)                                   # closed or open, the passport fills the same rectangle

def page7(n):
    """page_frame of p4_booklet_common, same numbers, with the new pager."""
    s = new_screen(); ground(s); cover_button(s)                 # first, so its shadow never dirties the page
    X, Y, W, H = PX0, PY0, PW, PH; c = s.c; cov = rrect(X - 8, Y - 5, W + 21, H + 10, 17); shadow(s, cov, dy=14, blur=20, alpha=.75); c.drawPath(cov, paint(COVER))
    for k in range(4): o = 8 - k * 2; c.drawPath(rrect(X, Y, W + o, H, (4, 14, 14, 4)), paint(CREAM if k % 2 else T.mix(CREAM, INK, .3)))
    page = rrect(X, Y, W, H, (4, 14, 14, 4)); c.drawPath(page, paint(CREAM)); c.save(); c.clipPath(page, True); pattern(c, X + W * .56, Y + 440)
    c.drawRect(skia.Rect.MakeLTRB(L, Y + 42, R, Y + 44), paint(COVER)); c.drawRect(skia.Rect.MakeXYWH(X, Y, 9, H), paint(INK, .07)); c.drawRect(skia.Rect.MakeXYWH(X + 9, Y, 1, H), paint(INK, .16)); c.restore()
    header(s, NAMES3[n - 1], Y + 23)
    s.changed(); WORDS.clear(); COVERS.clear(); INKED.clear(); pager(s, n); return s

def header(s, name, mid):
    """The page's own name ("Passport" is said by the cover and the tab), with the cover's emblem as a small printed mark before it.
    Left, not right: at the right edge a round mark reads as a button."""
    s.c.drawCircle(L + 11, mid, 11, paint(COVER)); globe4(s, L + 11, mid, 9.8, COVER, .7); s.changed(); say(s, name, L + 31, mid + 7.2, 'row', COVER)

def pager(s, n):
    """Dots and "2 of 3" in the middle; each side names the page it turns to, 44 high."""
    y = 741; x = 201 - (18 + 6 + 6 + 12) / 2
    for i in range(3): q = 18 if i == n - 1 else 6; s.c.drawPath(rrect(x, y - 12, q, 6, 3), paint(WHITE if i == n - 1 else 0xFF6E6E78)); x += q + 6
    s.changed(); say(s, f'{n} of 3', 201, y + 13, 'caption', WHITE, 'center')
    if n > 1: icon(s, 'caret-left', 22, y, 15, WHITE, weight='bold'); s.changed(); say(s, NAMES3[n - 2], 34, y + 5.4, 'caption', TEXT_2)
    if n < 3: icon(s, 'caret-right', 380, y, 15, WHITE, weight='bold'); s.changed(); say(s, NAMES3[n], 368, y + 5.4, 'caption', TEXT_2, 'right')

def cover_button(s):
    w = 30 + wide('Cover', 'caption', True) + 17; glass(s, 16, 62, w, 44); icon(s, 'caret-left', 33, 84, 15, WHITE, weight='bold'); s.changed(); say(s, 'Cover', 46, 89.4, 'caption', WHITE, strong=True)

def of_line(s, n, words, y, x=L):
    """23 of 50 states: the count, then its words, on one line (the kit's figure_line)."""
    return figure_line(s, n, words, x, y, INK)

def end7(s, name, dot=None, cover=True, dot_color=PINK):
    s.changed()
    chrome(s, 2, dot=dot, dot_color=dot_color); status_bar(s); home_indicator(s); nav.report(); print(s.save(OUT7 + name))

def the_wall(s, n, skip=('australia',)):
    W_ = load('wall'); of_line(s, n, 'countries', BASE); wall(s.c, W_, skip); s.changed(); return W_
