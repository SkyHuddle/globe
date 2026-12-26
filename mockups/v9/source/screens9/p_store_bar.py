"""One continent bar everywhere: the share picture's white-rimmed strip (q_share_common.strip), drawn by one function at any size.
bar(s, x0, y, w, h, share, shade): h is the whole height with its rim; the rim is .18 of it, the gaps .09; the first and last colour are round, the cuts between are straight."""
from p_store_lib import *
from q_passport_2 import *
import q_passport_common as QP
from kit.canvas import Screen as Scr
SHARE_ = (('NA', 5), ('SA', 3), ('EU', 9), ('AF', 1), ('AS', 1))
def bar(s, x0, y, w, h, share=SHARE_, shade=0xFF000000, soft=1.):
    c = s.c; rim = .18 * h; o = rrect(x0, y, w, h, h / 2, smooth=0); k = h / 18
    for dy, b, a in ((.7, .7, .36), (2.4, 2.4, .20)): c.save(); c.translate(0, dy * k); c.drawPath(o, paint(shade, a * soft, blur=b * k)); c.restore()
    c.drawPath(o, paint(WHITE)); g = max(1.2, .09 * h); W_ = w - 2 * rim; u = (W_ - g * (len(share) - 1)) / sum(n for _, n in share); x = x0 + rim
    c.save(); c.clipPath(rrect(x, y + rim, W_, h - 2 * rim, h / 2 - rim, smooth=0), True)
    for q, n in share: c.drawRect(skia.Rect.MakeXYWH(x, y + rim, n * u, h - 2 * rim), paint(COL[q])); x += n * u + g
    c.restore(); s.changed()


def overview_bar(bg=None):
    """q_passport_2.overview with the bar between the text margins, on the middle line of the old strip."""
    s = page8(1, bg); c = s.c; y = PY0 + 44 + 16 + 94 * CAP
    w = text(s, '19', L, y, size=94, width='semiexpanded', weight='bold', color=INK, tracking_em=-.045); s.changed(); say(s, 'countries', L + w + 11, y, 'title', INK)
    y = world(s, PX0 - 16.5, PX0 + PW - 11.5, y + 17, set(VISITS))
    y += 36; line2(s, len(SHARE), 'of 7 continents', y); y += 14; h = 26; bar(s, L - 1, y + 1.5, R - L + 2, 23, shade=0xFF2A1F08)
    y += h + 23; n = dict(SHARE); w = (R - L - 26) / 2
    for i, col in enumerate(KEY):
        x = L + i * (w + 26)
        for k, q in enumerate(col):
            b = y + k * 22; m = b - 5.4
            if q in n: c.drawCircle(x + 6, m, 6, paint(COL[q])); s.changed(); say(s, NAME[q], x + 20, b, 'caption', INK); say(s, n[q], x + w, b, 'caption', INK, 'right', strong=True)
            else: c.drawCircle(x + 6, m, 5.4, paint(EMPTY8, stroke=1.2)); s.changed(); say(s, NAME[q], x + 20, b, 'caption', SOFT)
    y += 66 + 14; hairline(s, L, R, y, 'paper'); y += 32; line2(s, 164, 'cities', y); y += 14; hairline(s, L, R, y, 'paper'); y += 32; line2(s, 23, 'of 50 states', y); return s


if __name__ == '__main__' and sys.argv[1] == 'passport':
    s = overview_bar(); s.changed(); chrome(s, 2); status_bar(s); home_indicator(s); s.save(OUT9 + 'after-bar-passport.png'); ba_sheet(NOW + 'passport/02-overview.png', OUT9 + 'after-bar-passport.png', 'ba-bar-passport.png')
