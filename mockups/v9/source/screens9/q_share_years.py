"""picture-years: the second design. The coloured years, edge to edge: no card, no ground of its own. The title stands on the first year's
colour and the totals on the last one's, so the whole picture is nothing but years."""
from q_share_common import *
from passport.data import VISITS, ORDER
NAME = dict(USA='United States', CAN='Canada', MEX='Mexico', CRI='Costa Rica', BHS='Bahamas', COL='Colombia', PER='Peru', BRA='Brazil', GBR='United Kingdom', FRA='France', ISL='Iceland', ITA='Italy', ESP='Spain', PRT='Portugal', NLD='Netherlands', DEU='Germany', GRC='Greece', MAR='Morocco', JPN='Japan')
from passport.util import CONT
def main(f=OUT + 'picture-years.png', story=False):
    Y = {}
    for k in ORDER: Y.setdefault(int(VISITS[k]['first_date'][:4]), []).append(k)
    HEAD, FOOT, GAP = 88 + STORY_DY * story, 52 + (FOOT_Y - STORY_FOOT) * story, 1.6; one = 19.5 if story else 30.; tot = 640 - HEAD - FOOT - GAP * (len(Y) - 1); more = sum(len(v) - 1 for v in Y.values()); add = (tot - one * len(Y)) / more; print('band', one, 'further', round(add, 1))
    s = canvas(WHITE); c = s.c; y = 0; ys = sorted(Y)
    for i, yr in enumerate(ys):
        ks = Y[yr]; h = one + add * (len(ks) - 1); top = y if i else 0; y0 = y + (HEAD if i == 0 else 0); b = y0 + h; end = 640 if i == len(ys) - 1 else b
        c.drawRect(skia.Rect.MakeLTRB(0, top, 360, end), paint(COL[CONT[ks[0]]])); m = y0 + h / 2; s.changed()
        z = h * .92; say(s, yr, M, m + z * CAP / 2, z, INK, 'expanded', track=-.035)
        lh = 14 if story else 19; nz = 13 if story else 17; q = m - (len(ks) - 1) * lh / 2
        for j, k in enumerate(ks): say(s, NAME[k], 360 - M, q + j * lh + nz * CAP / 2, nz, INK, align='right', track=-.008)
        y = b + GAP
    top = 24 + STORY_DY * story; say(s, '19 countries', M, top + 35 * CAP, 35, INK, track=-.025); say(s, 'one year at a time', M, top + 35 * CAP + 26, 17, INK, 'normal', 'semibold')
    foot(s, '23 states · 164 cities', 'Skyler', INK, INK, STORY_FOOT if story else FOOT_Y); return s.save(f)
if __name__ == '__main__': print(main()); print(main(OUT + 'story-years.png', True))
