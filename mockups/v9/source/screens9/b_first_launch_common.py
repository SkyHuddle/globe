"""Shared by the five first-launch screens: cached globes, the live counts row, the wall of names, the bottom row."""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
import hashlib, os
import numpy as np, skia
import c_add_common as A
from c_add_common import *
from scenes.globe4b import Globe, STATES, _rings, _state_rings

SCRATCH = '/home/user/v2/out/v5/first-launch/'; OUT = '/mnt/project-files/mockups/v5/first-launch/'
A.SCRATCH = SCRATCH; globe, sticker = A.globe, A.sticker
QUIET = 0xFFA9ADB6                                       # 8.8:1 on black
ALL19 = [k for k, *_ in COUNTRIES]
ISO = {n: k for k, n, _ in COUNTRIES}
HEAD = dict(size=32, tracking_em=-.02, **BIG)

# The first 30 for someone whose home is in the United States: home, its neighbours, then the places people from there go most.
FIRST30 = [('United States', NA), ('Canada', NA), ('Mexico', NA), ('United Kingdom', EU), ('France', EU), ('Italy', EU), ('Dominican Republic', NA), ('Bahamas', NA), ('Spain', EU),
           ('Jamaica', NA), ('Germany', EU), ('Japan', AS), ('Brazil', SA), ('Costa Rica', NA), ('Greece', EU), ('Ireland', EU), ('Netherlands', EU), ('Portugal', EU), ('Colombia', SA),
           ('Peru', SA), ('Switzerland', EU), ('Thailand', AS), ('India', AS), ('Australia', OC), ('Iceland', EU), ('Morocco', AF), ('Aruba', NA), ('China', AS), ('Austria', EU), ('Egypt', AF)]
REST = [('Afghanistan', AS), ('Albania', EU), ('Algeria', AF), ('Andorra', EU), ('Angola', AF), ('Antigua and Barbuda', NA), ('Argentina', SA), ('Armenia', AS), ('Azerbaijan', AS), ('Bahrain', AS), ('Bangladesh', AS)]
X0, X1, H, GAP, SIZE = 12, 390, 45, 4, 20
CH = dict(size=SIZE, tracking_em=-.012, **BIG)


def blit(s, px): s.blit(px, 0, 0); s.changed()


def fade(s, y0, y1, a0=0., a1=1., x0=0, x1=402):
    q = [0, .25, .5, .75, 1]; f = lambda t: t * t * (3 - 2 * t)
    s.c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), paint(T.BLACK, shader=linear(0, y0, 0, y1, [T.rgba(T.BLACK, a0 + (a1 - a0) * f(t)) for t in q], q))); s.changed()


def counts_row(s, values, live=None, y=98, step=116):
    """The app's own counts, where they will always be. While you tick, the one you are changing stays white and the others step back."""
    for i, (n, word) in enumerate(values):
        x = 201 + (i - 1) * step; col = T.WHITE if live in (None, i) else 0xFF8C9099
        text(s, n, x, y, size=44, tracking_em=-.025, align='center', color=col, **BIG)
        text(s, word, x, y + 20, size=16, width='semiexpanded', weight='semibold', tracking_em=-.005, align='center', color=col)
    s.changed()


def rows(names, least=13, ahead=4):
    """Break the names into rows in their own order; every row is then stretched to both edges, like bricks.
    If the next name does not fit, one of the four after it may come forward to fill the row, so nothing is far out of its place."""
    left = list(names); out = []; need = lambda t: measure(t, **CH) + 22 + 2 * least
    while left:
        row = [left.pop(0)]; used = need(row[0][0]); i = 0
        while i < min(ahead, len(left)):
            w = need(left[i][0]) + GAP
            if used + w <= X1 - X0: row.append(left.pop(i)); used += w; i = 0
            else: i += 1
        out.append(row)
    return out


def brick(s, x, y, w, t, col, on, a=1., press=0):
    c = s.c; tw = measure(t, **CH) + (22 if on else 0); c.drawPath(rrect(x, y, w, H, 12), paint(col if on else TILE, a)); tx = x + (w - tw) / 2
    if on: check(s, tx + 6, y + H / 2, 6, T.rgba(INK, a), 3); tx += 22
    text(s, t, tx, y + H / 2 + 7.2, color=T.rgba(INK if on else T.WHITE, a), optical=False, **CH)


def wall(s, y, names, ticked, end=880, alpha=lambda i: 1., drop=lambda i: 0., ahead=4):
    R = rows(names, ahead=ahead)
    for i, row in enumerate(R):
        if y > end: break
        W = [measure(t, **CH) + 22 for t, _ in row]; pad = min((X1 - X0 - GAP * (len(row) - 1) - sum(W)) / len(row), 999); x = X0
        for (t, col), w in zip(row, W):
            if y > -H: brick(s, x, y + drop(i), w + pad, t, col, t in ticked, alpha(i))
            x += w + pad + GAP
        y += H + GAP
    s.changed(); return y


def bottom(s, left, right, arrow=True, lw=62, top=766):
    """Two pieces of glass, always in the same place: a small one at the left, the way on at the right."""
    fade(s, top, 840, 0, 1); s.c.drawRect(skia.Rect.MakeLTRB(0, 839.6, 402, 874), paint(T.BLACK)); s.changed()
    dark_glass(s, 21, 791, lw, 62, tint=.66); x = 21 + lw + 12; w = 381 - x; dark_glass(s, x, 791, w, 62, tint=.66)
    if left == 'search': icon(s, 'magnifying-glass', 21 + lw / 2, 822, 25, T.WHITE)
    else: text(s, left, 21 + lw / 2, 828.6, size=19, align='center', **BIG)
    m = x + w / 2 - (10 if arrow else 0); tw = text(s, right, m, 829, size=20, align='center', **BIG)
    if arrow: icon(s, 'caret-right', m + tw / 2 + 17, 822, 17, T.WHITE)
    s.changed()


def finish(s, name): status_bar(s); home_indicator(s); print(s.save(OUT + name))
