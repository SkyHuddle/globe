"""Shared by the first-launch screens of the v7 pass (w_first_launch_1 to 8): everything on the shared kit u_kit.
Holds what only this flow needs: cached globes, the wall of names, the row with search and the way on, the field, the keyboard."""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
import os
import b_first_launch_common as F0
from b_first_launch_common import globe, FIRST30, REST, ISO, ALL19, NA, SA, EU, AF, AS, OC, TILE, check
from r2_04_zoom_country import halo_text
from r3_01_map import marker, HEIGHT as PIN
from u_kit import *

F0.A.SCRATCH = '/home/user/v2/out/v7/first-launch/'; OUT = '/mnt/project-files/mockups/v7/first-launch/'
DIM = 0xFF9CA0A9                                         # the counts you are not changing: 7.4:1 on the ground
CARET = 0xFFFFC53D
KEYS_Y = 560                                             # the keyboard's top
BALL = dict(cx=603, cy=759, radius=345, roll_deg=0)      # the whole ball on the wall: y 138 to 368, the same on 3, 3b and 7
ASK_Y, WALL_Y = 404, 438                                 # the question's baseline; the first row of names
H, ROW, SIDE = 44, 52, 6                                 # a name: 44 high, 8 between rows, 6 between names
FOOT = 797                                               # the button row: 50 high, its middle on the tab bar's middle (822)


def show(s, px): s.blit(px, 0, 0); s.changed(); space(s)


def sink(s, y0, y1, up=False):
    """What runs under an edge melts into GROUND: downwards from y0 to y1, or upwards."""
    q = [0, .25, .5, .75, 1]; f = lambda t: t * t * (3 - 2 * t); a = [f(1 - t) if up else f(t) for t in q]
    s.c.drawRect(skia.Rect.MakeLTRB(0, y0, 402, y1), paint(GROUND, shader=linear(0, y0, 0, y1, [T.rgba(GROUND, v) for v in a], q))); s.changed()


def cover(s, y0, y1): s.c.drawRect(skia.Rect.MakeLTRB(0, y0, 402, y1), paint(GROUND)); s.changed()


def tally(s, n, st, c, live=None):
    """The kit's counts. While you tick, the one you are changing stays white."""
    w = (('country', 'countries')[n != 1], ('state', 'states')[st != 1], ('city', 'cities')[c != 1])
    counts_row(s, (n, st, c), w, colors=[WHITE if live in (None, i) else DIM for i in range(3)])


def back(s): round_button(s, 'caret-left', MARGIN + 22, 152)      # opposite the place the clock button has on the Map


def pin(s, g, la, lo, h=PIN):
    x, y, *_ = g.project(la, lo); marker(s, float(x) / 3, float(y) / 3, h); s.changed(); return float(x) / 3, float(y) / 3


def edge(s, g, iso='USA', w=1.):
    """The white border every visited country has. The States keep their own colour state by state, so their outer border is drawn here."""
    from scenes.globe4b import _rings
    p = skia.Path()
    for poly in _rings(iso):
        r = np.asarray(poly[0]); x, y, vis, _ = g.project(r[:, 1], r[:, 0])
        if len(r) > 40 and np.all(vis): p.addPoly([skia.Point(float(a) / 3, float(b) / 3) for a, b in zip(x, y)], True)
    s.c.drawPath(p, paint(0xFFFFE9E6, .92, stroke=w)); s.changed()


def ask(s, words, step, y=ASK_Y, sub='Often visited from the US'):
    if sub: put(s, sub, MARGIN, y + 21, 'caption', TEXT_2)
    put(s, words, MARGIN, y, 'headline'); put(s, step, RIGHT, y, 'caption', TEXT_2, 'right')


def rows(names, ahead=4, least=25):
    """Names in their own order, broken into rows that are stretched to both margins. One of the next four may come forward to fill a row."""
    left = list(names); out = []
    while left:
        row = [left.pop(0)]; used = wide(row[0][0], 'body', True) + 2 * least; i = 0
        while i < min(ahead, len(left)):
            w = wide(left[i][0], 'body', True) + 2 * least + SIDE
            if used + w <= CONTENT_W: row.append(left.pop(i)); used += w; i = 0
            else: i += 1
        out.append(row)
    return out


def name_tile(s, x, y, w, t, col, on, home=False, bold=None):
    """One name. The word never moves: ticking changes the colour and puts a small tick in the corner."""
    s.c.drawPath(rrect(x, y, w, H, RADIUS.tile), paint(col if on else TILE)); s.changed(); ink = INK if on else WHITE; m = x + w / 2; b = y + 28.2
    if bold is None: put(s, t, m, b, 'body', ink, 'center', strong=True)
    else:                                                # search: the letters you typed are bold, the rest is regular
        i, n = bold; A, B, C = t[:i], t[i:i + n], t[i + n:]; r = dict(size=17, width='semiexpanded', weight='regular', tracking_em=-.006)
        ws = [measure(A, **r) if A else 0, wide(B, 'body', True), measure(C, **r) if C else 0]; xx = m - sum(ws) / 2
        for q, k, st in ((A, ws[0], 0), (B, ws[1], 1), (C, ws[2], 0)):
            if q: put(s, q, xx, b, 'body', ink, strong=True) if st else text(s, q, xx, b, color=ink, optical=False, **r)
            xx += k
    if home: icon(s, 'house', x + w - 13, y + 12.5, 13, INK, weight='fill')
    elif on: check(s, x + w - 13, y + 12.4, 3.9, INK, 2.2)
    s.changed()


def wall(s, y, names, ticked, end=880):
    for row in rows(names):
        if y > end: break
        W = [wide(t, 'body', True) for t, _ in row]; pad = (CONTENT_W - SIDE * (len(row) - 1) - sum(W)) / len(row); x = MARGIN
        for (t, col), w in zip(row, W):
            if y > -H: name_tile(s, x, y, w + pad, t, col, t in ticked, home=t == 'United States' and t in ticked)
            x += w + pad + SIDE
        y += ROW
    return y


def foot(s, label, icon_name=None, melt=(770, 796)):
    """Search at the left, quiet; the way on at the right, solid white. The list melts away before the row begins."""
    if melt: sink(s, *melt); cover(s, melt[1] - .4, 874)
    round_button(s, 'magnifying-glass', MARGIN + 22, FOOT + 25); primary_button(s, label, 72, FOOT, RIGHT - 72, icon_name=icon_name)


def field(s, x, y, w, typed, ghost='', lead='magnifying-glass'):
    """The one field: a 44 high capsule, white line while it is active, yellow caret, a clear button."""
    c = s.c; c.drawPath(capsule(x, y, w, 44), paint(TILE)); c.drawPath(capsule(x + .75, y + .75, w - 1.5, 42.5), paint(WHITE, stroke=1.5)); s.changed()
    icon(s, lead, x + 24, y + 22, 19, WHITE, weight='fill' if lead == 'house' else 'bold'); tx = x + 44; b = y + 28.1
    n = put(s, typed, tx, b, 'body', strong=True); c.drawPath(capsule(tx + n + 1.6, y + 11.5, 2.2, 21), paint(CARET))
    if ghost: text(s, ghost, tx + n + 5.4, b, size=17, width='semiexpanded', weight='regular', tracking_em=-.006, color=TEXT_2, optical=False)
    c.drawCircle(x + w - 22, y + 22, 9.5, paint(DIM)); q = paint(TILE, stroke=2.1)
    for d in (3.3, -3.3): c.drawLine(x + w - 25.3, y + 22 - d, x + w - 18.7, y + 22 + d, q)
    s.changed()


def keyboard(s, ret='done', live=True, y=KEYS_Y):
    """The system keyboard, as in c_add_3, with the word on its return key. live: that key is lit because it has something to do."""
    KEY, KEY2, KB = 0xFF6B6D73, 0xFF46484E, 0xFF2A2B2F; c = s.c; c.drawPath(rrect(0, y, 402, 874 - y + 30, (26, 26, 0, 0)), paint(KB)); y += 12
    def key(x, w, t=None, ic=None, col=KEY, size=23, ink=WHITE):
        c.drawPath(rrect(x, y + 1.2, w, 43, 8), paint(T.BLACK, .45)); c.drawPath(rrect(x, y, w, 43, 8), paint(col))
        if t: text(s, t, x + w / 2, y + (29.5 if size > 18 else 27.5), size=size, align='center', color=ink, weight='semibold' if ink != WHITE else 'regular')
        if ic: icon(s, ic, x + w / 2, y + 21.5, 22, WHITE, weight='regular')
    for t, x0 in (('qwertyuiop', 4), ('asdfghjkl', 23.8)):
        for i, ch in enumerate(t): key(x0 + i * 39.6, 33.6, ch)
        y += 54
    key(4, 44, ic='arrow-fat-up', col=KEY2)
    for i, ch in enumerate('zxcvbnm'): key(63.4 + i * 39.6, 33.6, ch)
    key(354, 44, ic='backspace', col=KEY2); y += 54
    key(4, 92, '123', col=KEY2, size=17); key(102, 198, 'space', size=17); key(306, 92, ret, col=WHITE if live else KEY2, size=17, ink=INK if live else WHITE)
    icon(s, 'smiley', 38, 833, 27, 0xFFD5D7DB, weight='regular'); icon(s, 'microphone', 364, 833, 26, 0xFFD5D7DB, weight='regular'); s.changed()


def done(s, name): nav.report(); save(s, OUT + name)
