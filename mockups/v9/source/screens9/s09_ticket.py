"""One trip as a ticket, held upright.  cd /home/user/v2 && python3 screens/s09_ticket.py [out.png] [variant]"""
import sys; sys.path.insert(0, '/home/user/v2')
import math, numpy as np
from kit import *
from passport.util import (laea, world, ring_path, mask_arr, smooth, rng, rgb, color, date, ink_for, font, fit_font, tw, CAP, MONTHS, ndi)
from passport.stamps import _hang
from passport.ticket import CARD, TXT, _dates
from passport.data import TRIPS, VISITS

W, H = 330, 610                 # Edmondson card, 57.2 x 31 mm, stood on its short side (1 : 1.85)
TEAR = 404                      # the stub is torn off below this line
M = 19; EDGE = 45           # margin; the strip on the right that carries the year, so a stack shows its years
K = skia.Paint


# ---------- data ----------
def visit_trip(iso, name, serial, hours):
    """A neighbour ticket made from the same visit the passport stamp uses. The day print is seeded from the visit."""
    v = VISITS[iso]; a = date(v['first_date']); r = rng('print' + v['visit_id']); days = []
    for _ in range(min(14, v['days'])):
        d = np.zeros(24)
        for c, s, n in hours: d += n * r.uniform(.3, 1.2) * np.exp(-((np.arange(24) - c - r.normal(0, .8)) / s) ** 2)
        days.append(''.join(str(int(min(9, x))) for x in d))
    end = a.fromordinal(a.toordinal() + v['days'] - 1)
    pl = sorted(v['places'], key=lambda p: -p[2])
    return dict(places=[(p[3], p[2], p[0], p[1]) for p in pl if p[2]][:4], country_name=name, start=v['first_date'], end=end.isoformat(),
                nights=v['days'] - 1, places_count=0, photos=v['photos'], serial=serial, finished=True, day_print=days)


# ---------- the card ----------
def coast(trip, w, h, k, cx=.60, cy=.60, km=235):
    """Under-print: the shore around the trip, echoed out to sea. Same line engine as the book's pages, drawn larger."""
    pts = np.array([(q[3], q[2]) for q in trip['places']]); c = (pts.min(0) + pts.max(0)) / 2; pr = laea(*c); P = pr(pts)
    s = min(150 / max(1e-6, np.ptp(P[:, 0])), 150 / max(1e-6, np.ptp(P[:, 1])), 1 / math.radians(km / 111 / w)); ox, oy = w * cx, h * cy
    q, pad = 2, 60; srf = skia.Surface(int((w + 2 * pad) * q), int((h + 2 * pad) * q)); g = srf.getCanvas(); g.clear(0); g.scale(q, q); g.translate(pad, pad)
    for polys in world().values():
        for r in polys:
            r = r[0]
            if np.hypot(*(r - c).T).min() < 9 and np.ptp(r[:, 0]) < 120:
                a = ring_path([pr(r)], s, ox, oy); g.drawPath(a, K(AntiAlias=True)); g.drawPath(a, K(AntiAlias=True, Style=K.kStroke_Style, StrokeWidth=1.2))
    m = ndi.gaussian_filter(mask_arr(srf), 2.6 * q) > .5; place = [(float(a * s + ox), float(b * s + oy)) for a, b in P]
    if m.all() or not m.any(): return None, place
    d = ndi.gaussian_filter((ndi.distance_transform_edt(~m) - ndi.distance_transform_edt(m)) / q, 1.6 * q)[pad * q:int((pad + h) * q), pad * q:int((pad + w) * q)]
    D = ndi.zoom(d, (round(h * k) / d.shape[0], round(w * k) / d.shape[1]), order=3)
    f = 7.5 * np.log1p(np.maximum(D, 0) / 20); gr = np.maximum(np.hypot(*np.gradient(f)), 1e-5); n = np.round(f)
    cov = np.clip(.27 * k + .5 - np.abs(f - n) / gr, 0, 1) * (n >= 1) * (1 - .55 * smooth(20, 260, D))
    return np.maximum(cov, np.clip(.6 * k + .5 - np.abs(D) / np.maximum(np.hypot(*np.gradient(D)), .05), 0, 1) * 1.6), place


def day_print(c, x, y, w, h, days, start, numbers=True):
    """The day print, turned with the ticket: one row a day, hours run left to right like the time line below; a dot is an hour with photos."""
    n = len(days); g = max(1, math.ceil(n / 7)) if n > 10 else 1
    rows = [np.max([[int(ch) for ch in d] for d in days[i:i + g]], 0) for i in range(0, n, g)]
    gut = 26 if numbers else 0; dx = (w - gut) / 23; dy = h / max(1, len(rows) - 1)
    for i, row in enumerate(rows):
        yy = y + i * dy
        if numbers:
            f = font(12.5, 84, 600); _hang(c, str(start.fromordinal(start.toordinal() + i * g).day), x, yy + 12.5 * CAP / 2, f, K(AntiAlias=True, Color=color(TXT)))
        for hr, v in enumerate(row):
            r = .7 if v == 0 else min(dx * .56, 2.0 + 1.62 * math.sqrt(v))
            c.drawCircle(x + gut + hr * dx, yy, r, K(AntiAlias=True, Color=color(TXT, .42) if v == 0 else color(ink_for(hr + .5))))


def ticket(c, x, y, t, w=W, h=H, light=1.0, rot=0.0, pivot=(.3, .8), numbers=True):
    k = 3; a, b = date(t['start']), date(t['end']); card = rgb(CARD[b.year % 10])
    shape = skia.Path().addRoundRect(skia.Rect.MakeWH(w, h), 4, 4)
    ny = 196                                                                                # the clip, on what was the ticket's lower edge
    shape = skia.Op(shape, skia.Path().addRoundRect(skia.Rect.MakeXYWH(-6, ny, 15, 10), 2, 2), skia.kDifference_PathOp)
    c.save(); c.translate(x + w * pivot[0], y + h * pivot[1]); c.rotate(rot); c.translate(-w * pivot[0], -h * pivot[1])
    for dx, dy, s, o in ((1.5, 2, 2, .60), (8, 9, 12, .62)):
        c.save(); c.translate(dx, dy); c.drawPath(shape, K(AntiAlias=True, Color=skia.Color(0, 0, 0, int(255 * o)), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, s))); c.restore()
    c.saveLayer(skia.Rect.MakeLTRB(-6, -6, w + 8, h + 8), None)
    for dx, dy, m in ((1.0, 1.6, .40), (.5, .85, .68)):                                     # thickness of the board
        c.save(); c.translate(dx, dy); c.drawPath(shape, K(AntiAlias=True, Color=color([v * m for v in card]))); c.restore()
    c.drawPath(shape, K(AntiAlias=True, Color=color(card)))
    c.save(); c.clipPath(shape, True); P = K(AntiAlias=True, Color=color(TXT))
    cov, place = coast(t, w, TEAR, k)
    if cov is not None:
        im = np.empty(cov.shape + (4,), np.uint8); im[..., :3] = TXT; im[..., 3] = np.clip(cov * .235 * 255, 0, 255)
        c.drawImageRect(skia.Image.fromarray(im, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType), skia.Rect.MakeWH(w, TEAR), skia.SamplingOptions(skia.FilterMode.kLinear), K())
    for (px, py), q in zip(place, t['places']): c.drawCircle(px, py, 2.2 + 1.15 * math.sqrt(q[1]), P)
    # route
    names = t['places']; first = names[0][0] + (',' if len(names) > 1 else '')
    f = fit_font(first, w - M - EDGE, 92, wght=700, hi=112); by = 24 + f.getSize() * CAP; _hang(c, first, M, by, f, P)
    if len(names) > 1:
        g = fit_font(', '.join(n[0] for n in names[1:]), w - M - EDGE, 31, wght=600, hi=104); _hang(c, ', '.join(n[0] for n in names[1:]), M, by + 38, g, P)
    # the year, up the right-hand edge
    yf = font(28, 125, 700); c.save(); c.translate(w - 8 - 28 * CAP, 24); c.rotate(90); _hang(c, str(b.year), 0, 0, yf, P); c.restore()
    # facts, and the trip's number in this life
    _hang(c, _dates(a, b).rsplit(',', 1)[0], M, TEAR - 42, font(21, 84, 640), P)
    _hang(c, f"{t['nights']} nights, {t['places_count']} places, {t['photos']} photos", M, TEAR - 21, font(15, 92, 500), P)
    s = font(13.5, 84, 600); num = f"{t['serial']:04d}"; c.save(); c.translate(w - 7 - 13.5 * CAP, TEAR - 21 - tw(num, s, .1)); c.rotate(90); sx = 0
    for ch in num: c.drawString(ch, sx, 0, s, P); sx += s.measureText(ch) + 13.5 * .1
    c.restore()
    # stub
    f = font(27, 120, 700); _hang(c, t['country_name'], M, TEAR + 22 + 27 * CAP, f, P)
    d = f"{MONTHS[a.month - 1]} {a.year}"; g = font(17, 84, 600); c.drawString(d, M + tw(t['country_name'], f) + 10, TEAR + 22 + 27 * CAP, g, P)
    day_print(c, M, TEAR + 68, w - 2 * M - 2, h - TEAR - 68 - 24, t['day_print'], a, numbers)
    # light from the upper left, a soft fold at the tear
    p0, p1 = skia.Point(0, 0), skia.Point(w * 1.0, h * 1.02)
    c.drawRect(skia.Rect.MakeWH(w, h), K(Shader=skia.GradientShader.MakeLinear([p0, p1], [skia.Color(255, 255, 255, 58), skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 58)], [0, .36, 1]), Dither=True))
    c.drawRect(skia.Rect.MakeXYWH(0, TEAR - 8, w, 16), K(Shader=skia.GradientShader.MakeLinear([skia.Point(0, TEAR - 8), skia.Point(0, TEAR + 8)], [skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 24), skia.Color(255, 255, 255, 22), skia.Color(0, 0, 0, 0)], [0, .48, .56, 1])))
    c.drawPath(shape, K(AntiAlias=True, Style=K.kStroke_Style, StrokeWidth=1.1, Shader=skia.GradientShader.MakeLinear([p0, p1], [skia.Color(255, 255, 255, 150), skia.Color(255, 255, 255, 24), skia.Color(0, 0, 0, 40)], [0, .5, 1])))
    c.restore()
    n = int(w // 7); x0 = (w - (n - 1) * 7) / 2                                              # real holes
    for i in range(n):
        cx = x0 + i * 7; R = 1.85
        c.drawCircle(cx + .25, TEAR + .35, R, K(AntiAlias=True, Color=skia.Color(255, 255, 255, 60)))
        c.drawCircle(cx, TEAR, R, K(AntiAlias=True, BlendMode=skia.BlendMode.kClear))
        lip = skia.Path().addCircle(cx, TEAR, R)
        c.drawPath(skia.Op(lip, skia.Path().addCircle(cx - .3, TEAR - .4, R), skia.kDifference_PathOp), K(AntiAlias=True, Color=color([v * .5 for v in card])))
    if light < 1: c.drawRect(skia.Rect.MakeLTRB(-6, -6, w + 8, h + 8), K(Color=skia.Color(0, 0, 0, int(255 * (1 - light))), BlendMode=skia.BlendMode.kSrcATop))
    c.restore(); c.restore()


def chrome(s):
    t0 = t_date((2025, 12, 20), sample.LIFE0, sample.LIFE1)
    time_line(s, 806, ticks=sample.life_ticks(), labels=sample.year_labels(), graduations=sample.year_graduations(), mark=t0, mark_label='December 2025')
    glass_button(s, 'caret-left', 38); glass_button(s, 'export', 364)
    status_bar(s); home_indicator(s)


DAY = [(10, 1.6, 6), (13.5, 1.5, 4), (17.5, 1.6, 7), (21, 1.2, 3)]
NEIGH = [visit_trip('BRA', 'Brazil', 47, DAY), visit_trip('GRC', 'Greece', 51, DAY), visit_trip('JPN', 'Japan', 53, DAY)]


X, Y, ROT = 17, 135, -1.3


def main(out='/mnt/project-files/mockups/v2/09-ticket.png', numbers='1'):
    s = Screen(); c = s.c
    for t, rot, l, dx, dy in zip(NEIGH, (6.6, 4.4, 2.2), (.64, .76, .88), (55, 37, 18.5), (-16, -11, -6)):
        ticket(c, X + dx, Y + dy, t, light=l, rot=rot + ROT)
    ticket(c, X, Y, TRIPS['lisbon'], rot=ROT, numbers=numbers == '1')
    s.changed() if hasattr(s, 'changed') else None
    chrome(s); print(s.save(out))


if __name__ == '__main__':
    main(*sys.argv[1:])
