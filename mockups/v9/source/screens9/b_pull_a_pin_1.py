"""Pull a pin 1, lift-off: the plus just left the sheet and is stretching into a pin."""
from b_pull_a_pin_common import *


def drop(hx, hy, r, tx, ty):
    """A round button pulled into a teardrop: the head, and flanks that leave it tangentially and meet at the tip."""
    L = np.hypot(tx - hx, ty - hy); a = np.arctan2(ty - hy, tx - hx); t = .98; p = skia.Path(); P = lambda ang, k=1.: (hx + r * k * np.cos(ang), hy + r * k * np.sin(ang))
    x0, y0 = P(a - t); x1, y1 = P(a + t); p.moveTo(x0, y0); n = (-np.sin(a), np.cos(a)); m = (hx + (L * .74) * np.cos(a), hy + (L * .74) * np.sin(a))
    v = lambda ang, s: (-np.sin(ang) * s, np.cos(ang) * s); q0, q1 = v(a - t, r * .42), v(a + t, -r * .42)
    p.cubicTo(x0 + q0[0], y0 + q0[1], m[0] - n[0] * 5, m[1] - n[1] * 5, tx - n[0] * 1.6, ty - n[1] * 1.6); p.quadTo(tx + np.cos(a) * 2, ty + np.sin(a) * 2, tx + n[0] * 1.6, ty + n[1] * 1.6)
    p.cubicTo(m[0] + n[0] * 5, m[1] + n[1] * 5, x1 + q1[0], y1 + q1[1], x1, y1); p.close(); q = skia.Path(); q.addCircle(hx, hy, r); return skia.Op(p, q, skia.kUnion_PathOp)


HIDDEN = 'Cusco'


def main():
    import b_common as B; B.NAMES = {n for n in B.NAMES if n != HIDDEN}      # one marker would peek out from behind the pin
    s = globe_screen(); wheel_button(s); nav.glass_sheet(s, 762); s.changed(); bare = s.snapshot().copy()
    hx, hy = HOME; c = s.c
    text(s, 'Places', 28, 817, size=28, tracking_em=-.012, **BIG); text(s, 'Last trip: Peru', 28, 837, size=15, weight='medium', color=nav.SECOND, **MONA); passport_button(s, 288, hy, 50)
    a = s.snapshot(); y0 = 780 * 3; a[y0:, :, :3] = (bare[y0:, :, :3] * .60 + a[y0:, :, :3] * .40 + .5).astype(np.uint8); s.changed()
    # home, left empty
    c.drawCircle(hx, hy, 25, paint(T.BLACK, .22)); c.drawCircle(hx, hy, 24, paint(T.WHITE, .50, stroke=2)); s.changed()
    # the plus on its way to being a pin
    px, py = hx - 7, hy - 76; tip = (hx - 2.5, hy - 24); body = drop(px, py, 25, *tip)
    c.save(); c.translate(4, 9); c.drawPath(body, paint(T.BLACK, .42, blur=9)); c.restore()
    c.drawPath(body, paint(0xFF15120B, stroke=4.4)); c.drawPath(body, paint(T.WHITE)); s.changed()
    c.drawCircle(px, py, 6.9, paint(INK)); s.changed(); import c_navigation_common as C; C.plus(s, px, py, 11.2, 5.0, INK)
    # hint
    t = 'Drag onto the map'; w = measure(t, size=17, weight='semibold', **MONA) + 22 + 20 + 34; x = 296 - w; y = py - 42
    nav.dark_glass(s, x, y, w, 48, tint=.55); icon(s, 'arrow-up', x + 30, y + 24, 20, T.WHITE, weight='bold', rotate=-45); text(s, t, x + 50, y + 30, size=17, weight='semibold', **MONA)
    save(s, OUT + '01-lift-off.png')


if __name__ == '__main__': main()
