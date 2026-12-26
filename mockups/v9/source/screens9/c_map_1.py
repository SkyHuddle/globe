"""Concept: the Year Wheel. A fat wheel under the globe; every year is a wedge in the colours of the countries that were new that year."""
from c_map_common import *
Y = 2023
VIS = [k for k, _, y in COUNTRIES if y <= Y]; NEW = [k for k, _, y in COUNTRIES if y == Y]
ST = sorted({c['state'] for c in CITIES if c.get('state') and c['first_year'] <= Y}, key=STATES.index)
CAM = dict(cx=603, cy=1052, radius=572, lat0=17, lon0=-38, roll_deg=8)
CX, CY, R0, R1, STEP = 201, 962, 236, 336, 21.      # wheel: centre, inner and outer radius, degrees a year
from passport.util import CONT


def wedge(a0, a1, r0, r1):
    p = skia.Path(); o = lambda r: skia.Rect.MakeLTRB(CX - r, CY - r, CX + r, CY + r)
    p.arcTo(o(r1), a0 - 90, a1 - a0, True); p.arcTo(o(r0), a1 - 90, a0 - a1, False); p.close(); return p


def main(out=OUT + '01-year-wheel.png'):
    s = Screen(); g, full = planet(CAM, VIS, ST); _, before = planet(CAM, [k for k in VIS if k != 'BRA'], ST)
    # Brazil's colour is still pouring out of its pin
    rio = next(c for c in CITIES if c['name'] == 'Rio de Janeiro'); x, y, *_ = g.project(rio['lat'], rio['lon'])
    yy, xx = np.mgrid[0:2622, 0:1206].astype(np.float32); d = np.hypot(xx - x, yy - y); an = np.arctan2(yy - y, xx - x)
    edge = 158 + 9 * np.sin(an * 3 + 1) + 6 * np.sin(an * 7) ; m = np.clip((edge - d) / 1.5 + .5, 0, 1)[..., None]
    rim = np.exp(-((d - edge + 5) / 5) ** 2)[..., None] * .75 * (np.abs(full.astype(np.float32) - before).sum(-1, keepdims=True) > 24)
    px = before * (1 - m) + full * m; px = px + (255 - px) * rim
    s.blit(np.clip(px, 0, 255).astype(np.uint8), 0, 0)
    for n, h in (('Berlin', 19), ('Amsterdam', 19), ('Rio de Janeiro', 26)):
        c = next(c for c in CITIES if c['name'] == n); a, b, vis, _ = g.project(c['lat'], c['lon']); marker(s, a / 3, b / 3, h)
    n = [len(VIS), len(ST), sum(c['first_year'] <= Y for c in CITIES)]; print(n); counts(s, n)
    text(s, 'Brazil, Netherlands, Germany', 201, 583, size=20, width='semiexpanded', weight='bold', tracking_em=-.01, align='center')
    # the wheel
    c = s.c; c.drawCircle(CX, CY, R1 + 5, paint(0xFF000000)); c.drawCircle(CX, CY, R0 - 3, paint(0xFF17181C))
    for yr in range(2014, 2027):
        a = (yr - Y) * STEP
        if abs(a) > 75: continue
        on = yr == Y; r1 = R1 + (16 if on else 0); r0 = R0; gap = .45
        ks = [CONT[k] for k, _, v in COUNTRIES if v == yr] or [None]; w = (STEP - 2 * gap) / len(ks)
        c.save(); c.clipPath(wedge(a - STEP / 2 + gap, a + STEP / 2 - gap, r0, r1), skia.ClipOp.kIntersect, True)
        for i, k in enumerate(ks):
            q = a - STEP / 2 + gap + i * w; c.drawPath(wedge(q - .1, q + w + .1, r0, r1), paint(COL[k] if k else 0xFF33353B))
        if not on: c.drawPaint(paint(0xFF000000, .10))
        c.restore(); c.save(); c.translate(CX, CY); c.rotate(a)
        text(s, str(yr), 0, -(r0 + r1) / 2 + (13.5 if on else 9), size=37 if on else 25, width='semiexpanded', weight='bold', tracking_em=-.03, align='center', color=INK if ks[0] else T.WHITE)
        c.restore()
    c.drawPath(skia.Path().addPoly([skia.Point(201 - 9, 598), skia.Point(201 + 9, 598), skia.Point(201, 607)], True), paint(T.WHITE)); s.changed()
    nav.dark_glass(s, 201 - 36, 762, 72, 72); c.drawRoundRect(skia.Rect.MakeXYWH(188, 785, 9, 26), 2.5, 2.5, paint(T.WHITE)); c.drawRoundRect(skia.Rect.MakeXYWH(205, 785, 9, 26), 2.5, 2.5, paint(T.WHITE)); s.changed()
    nav.nav_button(s, 'x', 58, 822, 48); nav.nav_button(s, 'export', 344, 822, 48)
    status_bar(s); home_indicator(s); print(s.save(out))


if __name__ == '__main__': main()
