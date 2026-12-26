"""Shared by the three navigation ideas: the settled map with nothing on it, the little passport, the board."""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
import os, skia
from kit import *
import p4_00_cover as V
from screens.t2_01_map import map_scene
from scenes.globe4b import Globe, STATES
from scenes.world_data import cities, COUNTRIES

DIR = '/mnt/project-files/mockups/v4/navigation/'; SCRATCH = '/home/user/v2/out/v4/navigation/'
BLUE, INK = V.COVER, 0xFF14110A
MONA = dict(width='normal')


def passport(s, x, y, w, tilt=0., shadow=.55):
    """The booklet's own cover (p4_00_cover: 341 x 485), scaled whole; x, y is its top left before the tilt."""
    c = s.c; k = w / V.W; under = V.sweep(V.cover_shape(0, 0), V.D)
    c.save(); c.translate(x, y); c.rotate(tilt, w / 2, w * .5); c.scale(k, k)
    for dy, b, a in ((26, 34, shadow), (6, 7, shadow * .8)):
        c.save(); c.translate(3, dy); c.drawPath(under, paint(T.BLACK, a, blur=b)); c.restore()
    V.booklet(s, 0, 0, BLUE, 'pale'); cx = V.SPINE + (V.W - V.SPINE) / 2
    V.set_line(s, 'PASSPORT', cx, 76, 43, 122.5, 800, .045, V.WORDS); V.globe4(s, cx, 222, 104, BLUE, 5)
    V.set_line(s, 'SKYLER', cx, 413, 24, 117.5, 750, .20, V.WORDS); c.restore(); s.changed()


def mini(s, cx, cy, h=44):
    """The same booklet at button size: cover, fold, pages and the banded globe, no words."""
    c = s.c; w = h * .72; x, y = cx - w / 2, cy - h / 2; r = h * .1
    c.drawPath(rrect(x + 1.5, y + 3, w, h, r), paint(T.BLACK, .45, blur=3))
    c.drawPath(rrect(x + 2.4, y + 2.0, w, h, r), paint(V.dark(BLUE, .4))); c.drawPath(rrect(x + 1.4, y + 1.1, w, h, r), paint(V.CREAM))
    f = rrect(x, y, w, h, r); c.drawPath(f, paint(BLUE)); c.save(); c.clipPath(f, True)
    c.drawRect(skia.Rect.MakeXYWH(x, y, w * .11, h), paint(V.dark(BLUE, .3))); c.restore()
    c.drawPath(rrect(x + .5, y + .5, w - 1, h - 1, r - .5), paint(V.WHITE, .42, stroke=1.))
    V.globe4(s, x + w * .555, cy, w * .33, BLUE, max(.9, h * .021)); s.changed()


def plus(s, cx, cy, q=9., stroke=2.9, col=T.WHITE):
    p = paint(col, stroke=stroke); s.c.drawLine(cx - q, cy, cx + q, cy, p); s.c.drawLine(cx, cy - q, cx, cy + q, p); s.changed()


def finish(s, name):
    from kit import nav
    nav.report(); status_bar(s); home_indicator(s); print(s.save(DIR + name))
