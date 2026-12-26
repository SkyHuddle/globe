"""The year wheel's icon, several ways, at the size it is used."""
from p_globe_use import *
from q_globe import *
def wedge(cx, oy, a0, a1, r0, r1):
    p = skia.Path(); q = lambda r: skia.Rect.MakeLTRB(cx - r, oy - r, cx + r, oy + r); p.arcTo(q(r1), a0 - 90, a1 - a0, True); p.arcTo(q(r0), a1 - 90, a0 - a1, False); p.close(); return p
def icon_(c, cx, cy, n, step, gap, R1, R0, oy, up, als, cols=None, ptr=(3.9, 4.4), pg=1.3, corner=.8):
    def soft(col): return skia.Paint(AntiAlias=True, Color=col, Style=skia.Paint.kStrokeAndFill_Style, StrokeWidth=2 * corner, StrokeJoin=skia.Paint.kRound_Join)
    for i in range(-(n // 2), n // 2 + 1):
        r0, r1 = R0 + corner, R1 + (up if i == 0 else 0) - corner; k = lambda r: np.degrees((gap / 2 + corner) / r); m = i * step; h = step / 2
        p = skia.Path(); A = [(m - h + k(r1), r1), *[(m - h + k(r1) + (step - 2 * k(r1)) * j / 16, r1) for j in range(17)], *[(m + h - k(r0) - (step - 2 * k(r0)) * j / 16, r0) for j in range(17)]]
        p.addPoly([skia.Point(cx + r * np.sin(np.radians(a)), cy + oy - r * np.cos(np.radians(a))) for a, r in A], True); c.drawPath(p, soft(T.rgba(cols[i + n // 2] if cols else WHITE, als[abs(i)])))
    y = cy + oy - R1 - up - pg - corner; w, h = ptr[0] - corner, ptr[1] - corner; t = skia.Path(); t.addPoly([skia.Point(cx - w, y - h), skia.Point(cx + w, y - h), skia.Point(cx, y)], True); c.drawPath(t, soft(WHITE))
C3 = [COL['AS'], COL['NA'], COL['SA']]; C5 = [COL['EU'], COL['AS'], COL['NA'], COL['SA'], COL['OC']]
V = [dict(n=5, step=30, gap=1.3, R1=17, R0=9, oy=12.6, up=2.0, als=(1, .70, .44)),
     dict(n=5, step=33, gap=1.3, R1=16, R0=7.6, oy=11.4, up=2.2, als=(1, 1, 1), cols=C5),
     dict(n=3, step=38, gap=1.4, R1=17.5, R0=8, oy=13, up=2.2, als=(1, 1), cols=C3),
     dict(n=5, step=30, gap=1.3, R1=17, R0=9, oy=12.6, up=2.0, als=(1, 1, 1), cols=C5),
     dict(n=5, step=30, gap=1.3, R1=17, R0=8, oy=12.6, up=2.0, als=(1, .8, .55), cols=C5)]
s = Screen(); ground(s)
for i, v in enumerate(V):
    x = 40 + i * 60; glass(s, x - 22, 40, 44, 44); s.changed(); icon_(s.c, x, 62, **v); s.changed()
x = 40; glass(s, x - 22, 100, 44, 44); s.changed(); icon(s, 'clock-counter-clockwise', x, 122, 20.7, WHITE, weight='bold'); s.changed()
from PIL import Image
a = Image.fromarray(np.asarray(s.snapshot()[..., :3])); b = a.crop((0, 90, 1206, 450)); b.resize((2412, 720), 3).save('/tmp/globe/icons.png')
