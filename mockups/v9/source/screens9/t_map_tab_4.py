"""Map tab 4: "23 states" tapped. The count is pressed, says where it goes, and the bar's highlight is on its way there."""
from t_map_tab_common import *
from kit.nav import dark_glass, SOFT as DIMMED
from kit.nav3 import TABS3


def sliding_bar(s, a, b):
    """tab_bar3 with its highlight stretched from a to b (tab positions, fractions allowed), tail fading, head solid."""
    x, y, w, h = BAR; dark_glass(s, x, y, w, h); step = (w - 8) / 3; x0, x1 = x + 4 + step * a, x + 4 + step * (b + 1); c = s.c
    c.save(); c.clipPath(capsule(x0, y + 4, x1 - x0, h - 8), True)
    g = skia.GradientShader.MakeLinear([skia.Point(x0, 0), skia.Point(x1 - step * .9, 0)], [T.rgba(T.WHITE, .0), T.rgba(T.WHITE, .19)])
    c.drawRect(skia.Rect.MakeXYWH(x0, y, x1 - x0, h), skia.Paint(Shader=g, AntiAlias=True)); c.restore()
    c.drawPath(capsule(x1 - step, y + 4, step, h - 8), paint(T.WHITE, .08)); s.changed()
    for i, (label, name, size) in enumerate(TABS3):
        cx = x + 4 + step * (i + .5); col = T.WHITE if i == 2 else DIMMED
        icon(s, name, cx, y + 24.2, size, col, weight='fill'); text(s, label, cx, y + 49.4, size=10, weight='semibold', color=col, align='center', tracking_em=.006)


def main():
    s = globe_screen(dim=.34, counts=None); wheel_button(s)
    dark_glass(s, 201 - 52, 56, 104, 72, rt=24, tint=.10); s.c.drawPath(rrect(149, 56, 104, 72, 24), paint(T.WHITE, .16)); s.changed()
    for i, (n, word) in enumerate((('19', 'countries'), ('23', 'states'), ('164', 'cities'))):
        x = 201 + (i - 1) * 116; col = T.WHITE if i == 1 else T.rgba(T.WHITE, .52)
        text(s, n, x, 98, size=44, width='semiexpanded', weight='bold', tracking_em=-.025, align='center', color=col); text(s, word, x, 118, size=16, width='semiexpanded', weight='semibold', tracking_em=-.005, align='center', color=col)
    t = 'Opens your passport'; w = measure(t, size=15, weight='semibold', **SOFT); W = w + 28; x = 201 - W / 2
    dark_glass(s, x, 136, W, 34, tint=.55); text(s, t, 201, 158, size=15, weight='semibold', align='center', **SOFT)
    sliding_bar(s, .30, 1.86); add_button(s); save(s, OUT + '04-count.png')


if __name__ == '__main__': main()
