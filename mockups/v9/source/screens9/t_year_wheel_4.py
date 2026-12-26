"""4 Today: the last wedge, everything in, the poster on offer."""
from t_year_wheel_common import *
from kit.icons import icon
CAM = dict(cx=603, cy=146 * 3 + 520, radius=520, lat0=26, lon0=-42, roll_deg=0)


def poster(s, x, y, w, h):
    """The still that gets shared, small: a column for each year, a block for each new country, the first and last year under it."""
    c = s.c; c.drawPath(rrect(x, y, w, h, 14), paint(0xFF08090B)); n = len(YEARS); m = 11; bw = (w - 2 * m) / n; base = y + h - 25; u = (base - y - 11) / 3
    for i, yr in enumerate(YEARS):
        bx = x + m + i * bw; ks = new_in(yr)
        if not ks: c.drawPath(rrect(bx + .8, base - 3, bw - 1.6, 3, 1.5), paint(T.WHITE, .45))              # a year with nothing new: a stub
        for j, k in enumerate(ks): c.drawPath(rrect(bx + .8, base - (j + 1) * u + 1.6, bw - 1.6, u - 1.6, 2.6), paint(COL[CONT[k]]))
    st = dict(size=11, width='semiexpanded', weight='bold', color=T.rgba(T.WHITE, .86))
    text(s, str(YEARS[0]), x + m + .8, base + 14.5, **st); text(s, str(YEARS[-1]), x + w - m - .8, base + 14.5, align='right', **st); s.changed()


def main(y=2026):
    s = Screen(); g, px = planet(CAM, ORDER, STATES); s.blit(sink(px, 420, 560, .22), 0, 0)
    pins(s, g, CITIES, gap=30, h=13, bottom=462); counts(s, totals(y)); wheel(s, YEARS.index(y), slots())
    X, Y, W, H = 16, 474, 370, 112; nav.dark_glass(s, X, Y, W, H, rt=26, rb=26, blur=18, tint=.60)
    poster(s, X + 10, Y + 10, 150, H - 20); tx = X + 173
    text(s, 'Share your years', tx, Y + 53, size=17.5, width='semiexpanded', weight='bold', tracking_em=-.015)
    nav._seen(s, 'line', tx, Y + 62, 140, 13, nav.SECOND); text(s, '13 years, 19 countries', tx, Y + 74, size=14, weight='medium', color=nav.SECOND, width='normal')
    icon(s, 'export', X + W - 23, Y + H / 2 - 1, 21, T.WHITE); print('title ends', tx + measure('Share your years', size=18, width='semiexpanded', weight='bold', tracking_em=-.015))
    b = back_in(y); text(s, f'No new countries, {["", "one", "two", "three", "four", "five", "six"][len(b)]} trips back', 201, 622, size=20, width='semiexpanded', weight='bold', tracking_em=-.01, align='center')
    s.c.drawPath(capsule(CX - 56, HUB - 26, 112, 52), paint(T.WHITE)); text(s, 'Done', CX, HUB + 6.5, size=18, width='semiexpanded', weight='bold', color=INK, align='center')
    s.changed(); save(s, '04-today.png')
main()
