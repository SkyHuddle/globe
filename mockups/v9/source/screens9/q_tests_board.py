"""The two pairs, and the sheet with a verdict under each. python3 q_tests_board.py"""
from u_kit import *
from PIL import Image
OUT = '/mnt/project-files/mockups/v9/tests/'; SCR = '/home/user/v2/out/v9/tests/'; V8 = '/mnt/project-files/mockups/v9/'
XB = dict(width='semiexpanded', weight='bold')
PAIRS = [('map-by-day.png', [(SCR + 'map-day.png', 'By day'), (V8 + 'map-tab/01-home.png', 'As now, dark')],
          'Dark looks better: the continent colours glow.', 'By day it is friendlier, but blue sea on blue sky takes the pop away.'),
         ('places-on-paper.png', [(SCR + 'places-paper.png', 'On paper'), (V8 + 'places-tab/01-list.png', 'As now, dark')],
          'Paper looks better: warmer, and the tiles stand out.', 'It also matches the passport. This is the one to try for real.')]


def put_pic(s, f, x, y, w, k, r=44):
    h = w * 874 / 402; a = np.asarray(Image.open(f).convert('RGBA').resize((round(w * k), round(h * k)), Image.LANCZOS)); im = skia.Image.fromarray(np.ascontiguousarray(a), skia.kRGBA_8888_ColorType)
    p = rrect(x, y, w, h, r * w / 402); s.c.save(); s.c.clipPath(p, True); s.c.drawImageRect(im, skia.Rect.MakeXYWH(x, y, w, h), skia.SamplingOptions(skia.FilterMode.kLinear)); s.c.restore(); s.c.drawPath(p, paint(WHITE, .18, stroke=1)); s.changed(); return h


BG = 0xFF26282E
for name, two, *_ in PAIRS:
    s = Screen(24 * 3 + 804, 874 + 24 + 64, 3, bg=BG)
    for i, (f, t) in enumerate(two): x = 24 + i * 426; put_pic(s, f, x, 24, 402, 3); text(s, t, x + 201, 874 + 24 + 40, size=22, color=WHITE, align='center', **XB)
    s.changed(); print(s.save(OUT + name))
w, m, g, G_ = 330, 40, 18, 60; h = w * 874 / 402; s = Screen(m * 2 + 4 * w + 2 * g + G_, int(m + h + 158), 2, bg=BG)
for j, (_, two, v1, v2) in enumerate(PAIRS):
    x0 = m + j * (2 * w + g + G_)
    for i, (f, t) in enumerate(two): x = x0 + i * (w + g); put_pic(s, f, x, m, w, 2); text(s, t, x + w / 2, m + h + 30, size=17, width='normal', weight='semibold', color=T.rgba(WHITE, .82), align='center')
    ww = measure(v1, size=23, tracking_em=-.012, **XB); print(round(ww), 'of', 2 * w + g); text(s, v1, x0, m + h + 78, size=23, color=WHITE, tracking_em=-.012, **XB); text(s, v2, x0, m + h + 108, size=18, width='normal', weight='medium', color=T.rgba(WHITE, .86))
s.changed(); print(s.save(OUT + '00-light-tests.png'), s.px.shape)
