"""Widgets board: the two screens and the sheet."""
from q_widgets_common import *
F = [('01-home-screen', 'On the Home Screen'), ('02-lock-screen', 'On the Lock Screen'), ('03-widget-sheet', 'Every design, dark and light')]
h, m, g = 700, 36, 30; I = [Image.open(OUT + f + '.png').convert('RGBA') for f, _ in F]; W_ = [h * i.width / i.height for i in I]
s = Screen(int(sum(W_) + 2 * m + 2 * g), h + 2 * m + 44, 1.7, bg=0xFF17181C); x = m
for i, w, (_, t) in zip(I, W_, F):
    a = i.resize((round(w * 1.7), round(h * 1.7)), Image.LANCZOS); im = skia.Image.fromarray(np.ascontiguousarray(np.asarray(a)), skia.kRGBA_8888_ColorType); p = rrect(x, m, w, h, 30)
    s.c.save(); s.c.clipPath(p, True); s.c.drawImageRect(im, skia.Rect.MakeXYWH(x, m, w, h), skia.SamplingOptions(skia.FilterMode.kLinear)); s.c.restore(); s.c.drawPath(p, paint(WHITE, .14, stroke=1)); text(s, t, x + 4, m + h + 34, size=20, color=WHITE, **XB); x += w + g
s.changed(); print(s.save(OUT + '00-widgets-board.png'), s.px.shape)
