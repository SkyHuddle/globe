"""Version 3, add a place by dropping a pin.  python3 /home/user/v2/screens9/v3_04_add_pin.py [out.png]"""
import sys; sys.path.insert(0, '/home/user/v2')
from screens.v3_add_common import *

OUT = '/home/user/v2/out/v9/v3/04-add-pin.png'
CAMERA = dict(cx=603, cy=1350, radius=4550, lat0=KYOTO[0], lon0=KYOTO[1], roll_deg=14)      # Kyoto exactly under the pin


def teardrop(x, y, r, tail):
    """A pin with its tip at (x, y): head of radius r, its centre r + tail above the tip, sides tangent to the head."""
    import math
    d = r + tail; cy = y - d; a = math.degrees(math.acos(r / d)); p = skia.Path()
    oval = skia.Rect.MakeLTRB(x - r, cy - r, x + r, cy + r)
    p.arcTo(oval, 90 + a, 360 - 2 * a, True); p.lineTo(x, y); p.close(); return p, cy


def big_pin(s, x, y, lift=22, r=32, tail=20):
    """White, near-black edge as on the small pins, a violet eye: held `lift` pt over the ring that marks the spot."""
    c = s.c
    c.drawOval(skia.Rect.MakeXYWH(x - 13, y - 3, 42, 18), paint(0xFF04102A, .50, blur=5))      # the shadow falls away from the light, down and right
    c.drawCircle(x, y, 8.5, paint(INK, stroke=4.0)); c.drawCircle(x, y, 8.5, paint(T.WHITE, stroke=2.4)); c.drawCircle(x, y, 1.8, paint(INK))
    p, cy = teardrop(x, y - lift, r, tail)
    q = paint(INK, stroke=4.2); q.setStyle(skia.Paint.kStrokeAndFill_Style); c.drawPath(p, q)
    q = paint(T.WHITE, stroke=1.2); q.setStyle(skia.Paint.kStrokeAndFill_Style); c.drawPath(p, q)
    c.drawCircle(x, cy, r * .56, paint(hexc(CONTINENT['AS']))); s.changed()


def main(out=OUT):
    s = Screen(); g, px = planet(CAMERA, only=('Tokyo',), tint_relief=.17, line=3.4); s.blit(px, 0, 0)
    scrim(s, 0, 0, 402, 84, .52, 0)
    x, y = [v / 3 for v in g.project(*KYOTO)[:2]]; big_pin(s, x, y)
    # where the pin is
    a, b = 'Kyoto, Japan', 'Move the map to place the pin'; A = dict(size=18, width='semiexpanded', weight='bold'); B = dict(size=14, weight='medium')
    w = max(measure(a, **A), measure(b, **B)) + 40; cy = 92
    nav.dark_glass(s, 201 - w / 2, cy - 29, w, 58); seen(s, a, 201 - 60, cy - 16, 120, 14); seen(s, b, 201 - w / 2 + 20, cy + 6, w - 40, 12, T.rgba(T.WHITE, .84))
    text(s, a, 201, cy - 2.5, align='center', **A); text(s, b, 201, cy + 17, align='center', color=T.rgba(T.WHITE, .84), **B)
    nav.nav_button(s, 'caret-left', 38, cy)
    # the one thing to do
    bx, by, bw, bh = 21, 797, 360, 50; tinted_capsule(s, bx, by, bw, bh)
    seen(s, 'Add Kyoto', 150, by + 16, 104, 18, GLYPH); text(s, 'Add Kyoto', 201, by + 31.7, size=19, width='semiexpanded', weight='bold', color=GLYPH, align='center')
    nav.report(); status_bar(s); home_indicator(s); print(s.save(out))


if __name__ == '__main__':
    main(*sys.argv[1:])
