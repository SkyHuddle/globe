"""Two tabs, the list of places: a tall glass sheet over the dimmed map, with the country sections of r2_02_places.
python3 /home/user/v2/screens9/t2_02_list.py [out.png]"""
import sys; sys.path.insert(0, '/home/user/v2'); sys.path.insert(0, '/home/user/v2/screens9')
import numpy as np, skia
from kit import *
from kit import nav, nav5
from screens import r2_02_places as p
from screens.t2_01_map import map_scene

OUT = '/home/user/v2/out/v9/v3/tabs2/02-places-sheet.png'
TOP, INSET = 192, 8                                    # 78 percent of the screen; section inset inside the sheet
SX, SW, SB = 8, T.W - 16, T.H - 8                      # glass_sheet's own rectangle
FADE = (828, 850)                                      # the list melts away here, above the home indicator


def search(s, x, y, w, h=42):
    s.c.drawPath(capsule(x, y, w, h), paint(T.WHITE, .11)); s.changed()
    col = T.rgba(T.WHITE, .66); icon(s, 'magnifying-glass', x + 23, y + h / 2, 17, col)
    text(s, 'Search places', x + 40, y + h / 2 + 6, size=17, color=col)


def main(out=OUT):
    s = map_scene(); nav5.list_button(s)
    s.c.drawRect(skia.Rect.MakeWH(T.W, T.H), paint(T.BLACK, .42)); s.changed()
    nav.glass_sheet(s, TOP)
    f = p.font(30, 112.5, 700); b = p.ink_bounds('Places', f)
    p.X, p.W = SX + INSET, SW - 2 * INSET; p.TX, p.RX = p.X + 16, p.X + p.W - 16       # sections 8 pt inside the sheet
    s.c.drawString('Places', p.TX - b.left(), TOP + 50, f, paint(T.WHITE)); s.changed()
    search(s, p.X, TOP + 66, p.W)
    glass = s.snapshot().copy(); y = TOP + 120; c = s.c
    clip = rrect(SX, TOP, SW, SB - TOP, 54)
    c.save(); c.clipPath(clip, True)
    for sec, tilt in zip(p.sections()[:2], (-5, 4)): y = p.section(s, y, *sec, tilt)
    c.restore(); print('sections end at', round(y - p.GAP), 'sheet ends at', SB)
    # the list runs on under the sheet's end: its last points melt into the glass
    a = s.snapshot(); y0, y1 = FADE[0] * 3, SB * 3; k = np.clip(np.arange(y1 - y0) / (3 * (FADE[1] - FADE[0])), 0, 1)[:, None, None]; k = k * k * (3 - 2 * k)
    a[y0:y1, :, :3] = (a[y0:y1, :, :3] * (1 - k) + glass[y0:y1, :, :3] * k + .5).astype(np.uint8); s.changed()
    nav.report(); status_bar(s); home_indicator(s); print(s.save(out)); return s


if __name__ == '__main__': main(*sys.argv[1:])
