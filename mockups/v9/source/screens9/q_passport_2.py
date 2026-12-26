"""2: Overview. 19 leads at twice the size of anything else, the flat world stands under it, the continents stand under it, and cities and
states are two calm lines. No US map: page three is that map. v9: the visited countries are small pieces of vinyl, the continents are the app's one bar."""
import q_air                                                 # more air after a figure that ends in 1
from q_passport_common import *
from q_stickers_world import world_vinyl as world
NAME = dict(NA='North America', SA='South America', EU='Europe', AF='Africa', AS='Asia', OC='Oceania', AN='Antarctica')
KEY = (('NA', 'SA', 'EU', 'AF'), ('AS', 'OC', 'AN')); EMPTY8 = 0xFF8C8575
def line2(s, n, words, y, x=L):
    w = say(s, n, x, y, 'headline', INK); say(s, words, x + w + 7, y, 'row', INK)
def overview(bg=None):
    s = page8(1, bg); c = s.c; y = PY0 + 44 + 16 + 94 * CAP
    w = text(s, '19', L, y, size=94, width='semiexpanded', weight='bold', color=INK, tracking_em=-.045); s.changed(); say(s, 'countries', L + w + 11, y, 'title', INK)
    y = world(s, PX0 - 16.5, PX0 + PW - 11.5, y + 17, set(VISITS)); print('map foot', y)
    y += 36; line2(s, len(SHARE), 'of 7 continents', y); y += 14; h = 26; continent_bar(s, L - 1, y + 1.5, R - L + 2, 23, shade=0xFF2A1F08)
    y += h + 23; n = dict(SHARE); w = (R - L - 26) / 2
    for i, col in enumerate(KEY):
        x = L + i * (w + 26)
        for k, q in enumerate(col):
            b = y + k * 22; m = b - 5.4
            if q in n: c.drawCircle(x + 6, m, 6, paint(COL[q])); s.changed(); say(s, NAME[q], x + 20, b, 'caption', INK); say(s, n[q], x + w, b, 'caption', INK, 'right', strong=True)
            else: c.drawCircle(x + 6, m, 5.4, paint(EMPTY8, stroke=1.2)); s.changed(); say(s, NAME[q], x + 20, b, 'caption', SOFT)
    y += 66 + 14; hairline(s, L, R, y, 'paper'); y += 32; line2(s, 164, 'cities', y); y += 14; hairline(s, L, R, y, 'paper'); y += 32; line2(s, 23, 'of 50 states', y); print('last line', y, 'page foot', PY0 + PH); return s
if __name__ == '__main__': end8(overview(), '02-overview.png')
