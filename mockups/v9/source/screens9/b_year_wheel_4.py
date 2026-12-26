"""4 Today: the last wedge, everything in, the poster on offer."""
from b_year_wheel_common import *
from kit.icons import icon
CAM = dict(cx=603, cy=146 * 3 + 520, radius=520, lat0=26, lon0=-42, roll_deg=0)


def poster(s, x, y, w, h):
    """The still that gets shared, small: a column for each year, a block for each new country."""
    c = s.c; c.drawPath(rrect(x, y, w, h, 9), paint(0xFF0B0C0F)); n = len(YEARS); m = 8; bw = (w - 2 * m) / n; u = (h - 2 * m - 3) / 3
    for i, yr in enumerate(YEARS):
        bx = x + m + i * bw
        c.drawPath(rrect(bx + .8, y + h - m - 2, bw - 1.6, 2, 1), paint(T.WHITE, .35))
        for j, k in enumerate(new_in(yr)): c.drawPath(rrect(bx + .8, y + h - m - 4 - (j + 1) * u + 1, bw - 1.6, u - 1.6, 2), paint(COL[CONT[k]]))
    s.changed()


def main(y=2026):
    s = Screen(); g, px = planet(CAM, ORDER, STATES); s.blit(sink(px, 420, 560, .22), 0, 0)
    pins(s, g, CITIES, gap=30, h=13, bottom=470); counts(s, totals(y)); wheel(s, YEARS.index(y), slots())
    X, Y, W, H = 16, 500, 370, 84; nav.dark_glass(s, X, Y, W, H, rt=26, rb=26, tint=.52)
    poster(s, X + 10, Y + 10, 122, 64); text(s, 'Share your years', X + 146, Y + 38, size=18, width='semiexpanded', weight='bold', tracking_em=-.01)
    text(s, 'A poster of 2014 to 2026', X + 146, Y + 59, size=14, weight='medium', color=nav.SECOND, width='normal'); icon(s, 'export', X + W - 26, Y + H / 2 - 1, 22, T.WHITE)
    b = back_in(y); text(s, f'No new countries, {["", "one", "two", "three", "four", "five", "six"][len(b)]} trips back', 201, 622, size=20, width='semiexpanded', weight='bold', tracking_em=-.01, align='center')
    s.c.drawPath(capsule(CX - 56, HUB - 26, 112, 52), paint(T.WHITE)); text(s, 'Done', CX, HUB + 6.5, size=18, width='semiexpanded', weight='bold', color=INK, align='center')
    s.changed(); save(s, '04-today.png')
main()
