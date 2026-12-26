"""Pull a pin 1, lift-off: the plus has just left its place beside the tab bar and is stretching into a pin."""
from t_pull_a_pin_common import *

HIDDEN = 'Cusco'                 # its marker would peek out from behind the pin
SLIDE, FADE = 5, .50             # how far the bar has gone down (pt), and how much of it is left


def teardrop(hx, hy, r, tx, ty):
    """A round button pulled into a teardrop: the head, and flanks that leave it tangentially and meet at the tip."""
    L = np.hypot(tx - hx, ty - hy); a = np.arctan2(ty - hy, tx - hx); t = .98; p = skia.Path(); P = lambda ang, k=1.: (hx + r * k * np.cos(ang), hy + r * k * np.sin(ang))
    x0, y0 = P(a - t); x1, y1 = P(a + t); p.moveTo(x0, y0); n = (-np.sin(a), np.cos(a)); m = (hx + (L * .74) * np.cos(a), hy + (L * .74) * np.sin(a))
    v = lambda ang, s: (-np.sin(ang) * s, np.cos(ang) * s); q0, q1 = v(a - t, r * .42), v(a + t, -r * .42)
    p.cubicTo(x0 + q0[0], y0 + q0[1], m[0] - n[0] * 5, m[1] - n[1] * 5, tx - n[0] * 1.6, ty - n[1] * 1.6); p.quadTo(tx + np.cos(a) * 2, ty + np.sin(a) * 2, tx + n[0] * 1.6, ty + n[1] * 1.6)
    p.cubicTo(m[0] + n[0] * 5, m[1] + n[1] * 5, x1 + q1[0], y1 + q1[1], x1, y1); p.close(); q = skia.Path(); q.addCircle(hx, hy, r); return skia.Op(p, q, skia.kUnion_PathOp)


def main():
    import b_common as B; B.NAMES = {n for n in B.NAMES if n != HIDDEN}
    s = home(); s.changed(); bare = s.snapshot().copy(); hx, hy = HOME; c = s.c
    # the bar on its way out: the shared bar, a little lower, half gone
    x, y, w, h = nav3.BAR3; nav3.BAR3 = (x, y + SLIDE, w, h); tab_bar(s, 0); nav3.BAR3 = (x, y, w, h)
    a = s.snapshot(); y0 = 700 * 3; a[y0:, :, :3] = (bare[y0:, :, :3] * (1 - FADE) + a[y0:, :, :3] * FADE + .5).astype(np.uint8); s.changed()
    # home, left empty
    c.drawCircle(hx, hy, 30, paint(T.BLACK, .26)); c.drawCircle(hx, hy, 29.5, paint(T.WHITE, .24, stroke=6, blur=2.2)); c.drawCircle(hx, hy, 30, paint(T.WHITE, .50, stroke=1.6)); s.changed()
    # the plus on its way to being a pin
    px, py = hx - 6, hy - 78; tip = (hx - 1.5, hy - 22); body = teardrop(px, py, 27, *tip)
    c.save(); c.translate(4, 9); c.drawPath(body, paint(T.BLACK, .42, blur=9)); c.restore()
    c.drawPath(body, paint(0xFF15120B, stroke=4.4)); c.drawPath(body, paint(T.WHITE)); s.changed()
    q = 9.6; p = paint(INK, stroke=4.2); c.drawLine(px - q, py, px + q, py, p); c.drawLine(px, py - q, px, py + q, p); s.changed()
    # hint
    t = 'Drag onto the map'; w = measure(t, size=17, weight='semibold', **MONA) + 22 + 20 + 34; x = px - 27 - 14 - w; y = py - 24
    nav.dark_glass(s, x, y, w, 48, tint=.55); icon(s, 'arrow-up', x + 30, y + 24, 20, T.WHITE, weight='bold', rotate=-45); text(s, t, x + 50, y + 30, size=17, weight='semibold', **MONA)
    print('hint', x, y, x + w, y + 48); save(s, OUT + '01-lift-off.png')


if __name__ == '__main__': main()
