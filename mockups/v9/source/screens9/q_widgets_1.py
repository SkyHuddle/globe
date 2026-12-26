"""Widgets 1: a plain Home Screen with the two small widgets and the medium one. Icons are blank on purpose, but for the app's own (app-icon/icon-1024.png)."""
from q_widgets_common import *


def wallpaper(s, stops=((0, 0xFFBFD3EA), (.45, 0xFFDCE4EC), (.78, 0xFFF2E6D6), (1, 0xFFF3D9C4))):
    s.c.drawRect(skia.Rect.MakeWH(402, 874), paint(shader=linear(60, 0, 300, 874, [c for _, c in stops], [p for p, _ in stops]))); s.changed()


ICON = 62; GX = [29, 29 + 94, 29 + 188, 29 + 282]            # four columns, the outer ones on the widgets' edges
TINTS = (0xFFFFFFFF, 0xFFE8EDF4, 0xFFFBF3E8, 0xFFDCE5EF)


def blank(s, x, y, k):
    p = rrect(x, y, ICON, ICON, 15); shadow(s, p, dy=2, blur=4, alpha=.10, color=0xFF101828); s.c.drawPath(p, paint(TINTS[k % 4], .92)); s.changed()



def our_icon(s, x, y):
    im = skia.Image.open(V8 + 'app-icon/icon-1024.png').withDefaultMipmaps(); p = rrect(x, y, ICON, ICON, 15); shadow(s, p, dy=2, blur=4, alpha=.16, color=0xFF101828)
    s.c.save(); s.c.clipPath(p, True); s.c.drawImageRect(im, skia.Rect.MakeXYWH(x, y, ICON, ICON), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)); s.c.restore(); s.changed()


if __name__ == '__main__':
    s = Screen(); wallpaper(s); number(s, 29, 78, 'dark'); newest(s, 29 + 182, 78, 'light'); globe(s, 29, 78 + 162 + 20, 'dark')
    y0 = 78 + 2 * (162 + 20)
    for r in range(3):
        for c in range(4):
            if r == 2 and c > 1: continue
            (our_icon(s, GX[c], y0) if r == c == 0 else blank(s, GX[c], y0 + r * 92, r * 3 + c))
    for i in range(3): s.c.drawCircle(201 + (i - 1) * 13, 742, 3.2, paint(0xFF2A3340, .85 if i == 0 else .28))
    s.changed(); d = rrect(12, 762, 378, 98, 37); s.c.drawPath(d, paint(WHITE, .42)); s.c.drawPath(d, paint(WHITE, .55, stroke=.7))
    for c in range(4): blank(s, GX[c], 780, c + 1)
    status_bar(s, dark_content=True); s.changed(); print(s.save(OUT + '01-home-screen.png'))
