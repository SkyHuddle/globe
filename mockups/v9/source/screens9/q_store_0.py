"""The row as a store page shows it: six side by side, small, on light grey. python3 q_store_0.py"""
from q_store_common import *
import glob
F = sorted(glob.glob(OUT + '0[1-6]-*.png')); assert len(F) == 6, F
w, gap, m = 230, 10, 24; h = w * 2796 / 1290; s = Screen(int(2 * m + 6 * w + 5 * gap), int(h + 2 * m), 2, bg=0xFFF2F2F5)
for i, f in enumerate(F):
    x = m + i * (w + gap); p = rrect(x, m, w, h, 17); im = Image.open(f).convert('RGBA').resize((int(w * 2), round(h * 2)), Image.LANCZOS); im = skia.Image.fromarray(np.ascontiguousarray(np.asarray(im)), skia.kRGBA_8888_ColorType)
    s.c.save(); s.c.clipPath(p, True); s.c.drawImageRect(im, skia.Rect.MakeXYWH(x, m, w, h), skia.SamplingOptions(skia.FilterMode.kLinear)); s.c.restore(); s.c.drawPath(p, paint(0xFF000000, .10, stroke=.7))
s.changed(); print(s.save(OUT + '00-store-row.png'), s.px.shape)
