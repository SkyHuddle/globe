"""Map tab 4: a finger on "23 states". While it is down every count says where it opens, with that tab's own icon."""
from w_map_tab_common import *
b_common.NAMES = spaced(); s = globe_screen(counts=None)             # the wheel button steps aside while a count is held
glass(s, 201 - 54, 57, 108, 94, RADIUS.card); s.c.drawPath(rrect(201 - 54, 57, 108, 94, RADIUS.card), paint(WHITE, .13)); s.changed()
counts_row(s)
for x in (22, 256): s.c.drawRect(skia.Rect.MakeXYWH(x, 58, 124, 66), paint(GROUND, .40))
s.changed()
for i, (ic, word) in enumerate((('identification-badge', 'Passport'), ('identification-badge', 'Passport'), ('map-pin', 'Places'))):
    name, size = nav3.TABS3[2 if word == 'Passport' else 1][1:]; x = 201 + (i - 1) * 116; col = WHITE if i == 1 else T.rgba(WHITE, .80)
    w = wide(word, 'label'); x0 = x - (w + 17) / 2; icon(s, name, x0 + 6, 136.6, 13.5, col, weight='fill'); put(s, word, x0 + 17, 141, 'label', col)
chrome(s, 0); save(s, OUT + '04-count.png')
