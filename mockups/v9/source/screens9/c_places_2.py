"""Places idea: Year dial. One year at a time, told as its trips; a thumb on the dial at the bottom rolls through the years.
python3 /home/user/v2/screens9/c_places_2.py [out.png] [year]"""
from c_places_common import *

TRIPS = [(t['month'], next(i for i, n in NAME.items() if n == t['country']), [x['name'] for x in t['stops']]) for t in trips_2026()][::-1]
YEARS = list(range(2014, 2027)); ROW, TOP = 113, 224
DIAL = 690                                             # top of the dial


def conts(year):
    out = []
    for c in cities(year=year): q = CONT[c['country']]; out += [q] if q not in out else []
    return out


def segmented(s, y=64, labels=('By country', 'By year'), on=1):
    w, h = 236, 36; x = M; nav.dark_glass(s, x, y, w, h, shadow=0); q = (w - 6) / 2
    s.c.drawPath(capsule(x + 3 + q * on, y + 3, q, h - 6), paint(WHITE, .20)); s.changed()
    for i, t in enumerate(labels): text(s, t, x + 3 + q * (i + .5), y + 23.4, size=15, weight='semibold', color=WHITE if i == on else SOFT, align='center')


def year_title(s, year, y=214):
    """The year as wide as the page; its figures take the colours of the continents it holds, latest first."""
    order = []
    for _, iso, _ in TRIPS:
        if CONT[iso] not in order: order.append(CONT[iso])
    t = str(year); f = font(100, 125, 700); tr = -.012
    def width(size): f.setSize(size); return sum(f.measureText(k) for k in t) + tr * size * 3
    size = 100 * 368 / width(100); f.setSize(size); x = M - ink_bounds(t[0], f).left()
    for i, k in enumerate(t):
        s.c.drawString(k, x, y, f, paint(COL[order[i % len(order)]])); x += f.measureText(k) + tr * size
    s.changed(); print('year size', size, 'cap', size * CAP)


def list_(names, room, st):
    lines, cur = [], ''
    for i, n in enumerate(names):
        w = n + (',' if i < len(names) - 1 else ''); t = (cur + ' ' + w).strip()
        if measure(t, **st) > room and cur: lines.append(cur); cur = w
        else: cur = t
    return lines + [cur]


def trip(s, i, month, iso, stops):
    y = TOP + i * ROW; cy = y + ROW / 2; left = i % 2 == 0; sx = 82 if left else 402 - 82
    tx = 168 if left else M; col = COL[CONT[iso]]; st = dict(size=16, weight='medium')
    L = list_(stops, 214, st); top = cy - (22 + 26 + 20 * len(L)) / 2 + 12
    text(s, month, tx, top + 3, size=15, weight='semibold', color=col)
    f = 26; room = 214
    while ink_bounds(NAME[iso], font(f, 112.5, 700)).width() > room: f -= .5
    big(s, NAME[iso], tx, top + 30, f)
    for j, l in enumerate(L): text(s, l, tx, top + 53 + 20 * j, color=T.rgba(WHITE, .74), **st)
    return iso, sx, cy, 124, (-5 if left else 5)


def road(s, n):
    """One line runs from sticker to sticker: the year's route, in visiting order."""
    p = skia.Path(); pts = [((82 if i % 2 == 0 else 320), TOP + (i + .5) * ROW) for i in range(n)]
    p.moveTo(*pts[0])
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]): p.cubicTo(x0, y0 + ROW * .80, x1, y1 - ROW * .80, x1, y1)
    s.c.drawPath(p, paint(WHITE, .34, stroke=2.4, dash=(1, 7.5))); s.changed()


def dial(s, year):
    c = s.c; y0 = DIAL
    for k in range(16 * 3): c.drawRect(skia.Rect.MakeXYWH(0, y0 - 16 + k / 3, 402, 1 / 3 + .02), paint(GROUND, ((k + 1) / 48) ** 1.4))
    c.drawRect(skia.Rect.MakeXYWH(0, y0, 402, 200), paint(GROUND)); s.changed()
    base, H, step = y0 + 64, 52, 362 / 13; most = max(len(cities(year=y)) for y in YEARS)
    tx = 20 + step * (YEARS.index(year) + .5); c.drawPath(rrect(tx - 15.5, y0 + 4, 31, 86, 12), paint(0xFF33363D)); c.drawPath(rrect(tx - 15.5, y0 + 4, 31, 86, 12), paint(WHITE, .85, stroke=1.6)); s.changed()      # the thumb
    for i, y in enumerate(YEARS):
        cx = 20 + step * (i + .5); on = y == year; C = cities(year=y); n = {}
        for k in C: n[CONT[k['country']]] = n.get(CONT[k['country']], 0) + 1
        w = 22 if on else 18; h = 0; tot = len(C) / most * H; c.save(); c.clipPath(rrect(cx - w / 2, base - tot, w, tot, 5), True)
        for q in ('NA', 'SA', 'EU', 'AF', 'AS'):
            if q in n: d = n[q] / most * H; c.drawRect(skia.Rect.MakeXYWH(cx - w / 2, base - h - d, w, d - .8), paint(T.mix(COL[q], GROUND, 0 if on else .42))); h += d
        c.restore()
        text(s, f"’{y % 100}", cx, base + 18, size=13 if not on else 14, weight='bold' if on else 'medium', color=WHITE if on else SOFT, align='center', tnum=True)
    s.changed()


def main(out=OUT + '02-year-dial.png', year=2026):
    s = Screen(bg=GROUND); n = 5; road(s, n); S = [trip(s, i, *t) for i, t in enumerate(TRIPS[:n - 1])]
    for a in S: sticker(s, *a[:3], 107, tilt=a[4])
    segmented(s); C = cities(year=year)
    year_title(s, year); dial(s, year)
    text(s, f'{len(C)} cities', 386, 88, size=17, weight='semibold', align='right')
    nav3.tab_bar3(s, 1); add_button4(s); status_bar(s); home_indicator(s); print(s.save(out))


if __name__ == '__main__': main(*sys.argv[1:])
