"""5 No year yet: a real new person in their first week. Three countries have a year; the other sixteen are simply not on the wheel, and one line under it says so.
The wheel holds only years with something in them. python3 y_year_wheel_5.py"""
from y_year_wheel_common import *
UP = 60                                                          # the whole wheel stands this much higher, to leave the line its place
CAM = dict(CAM_WHOLE, radius=495, cy=336 * 3)


def main():
    s = Screen(); g, px = planet(CAM, ORDER, STATES); s.blit(px, 0, 0); space(s)
    pins(s, g, WEEK_CITIES, gap=20, h=13, bottom=540); counts_row(s, (19, 23, len(WEEK_CITIES))); assert len(WEEK_CITIES) == 6
    wheel(s, len(DATED) - 1, [(str(y), [CONT[k]]) for y, k in DATED], cy=CY - UP)
    y, k = DATED[-1]; names(s, [(NAME[k], 1)], y=LINE - UP, over=f'New in {y}'); play(s, cy=744)
    from kit.canvas import linear
    s.c.drawRect(skia.Rect.MakeLTRB(0, 780, 402, 874), paint(shader=linear(0, 780, 0, 812, [T.rgba(GROUND, 0), T.rgba(GROUND, .6), GROUND], [0, .5, 1]))); s.changed()
    a, b = '16 countries have no year yet', 'Add years'; wa, wb = wide(a, 'caption'), wide(b, 'caption', True); x = 201 - (wa + 12 + wb + 14) / 2; by = 832
    put(s, a, x, by, 'caption', TEXT_2); put(s, b, x + wa + 12, by, 'caption', WHITE, strong=True); icon(s, 'caret-right', x + wa + 12 + wb + 9, by - 5.2, 12, WHITE, weight='bold')
    round_button(s, 'x', 38, ENDS - UP); done(s, '05-no-year-yet.png')
main()
