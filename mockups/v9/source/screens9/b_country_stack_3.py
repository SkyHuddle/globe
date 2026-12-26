"""Country stack 3: the United States opened, by state.  python3 b_country_stack_3.py"""
from b_country_stack_common import *
from passport.data import STATES as SEEN
SN = dict(IL='Illinois', WI='Wisconsin', MI='Michigan', IN='Indiana', OH='Ohio', NY='New York', NJ='New Jersey', PA='Pennsylvania', MA='Massachusetts', FL='Florida', GA='Georgia',
          TN='Tennessee', LA='Louisiana', TX='Texas', CO='Colorado', UT='Utah', AZ='Arizona', NV='Nevada', CA='California', OR='Oregon', WA='Washington', MN='Minnesota', MO='Missouri')
FIPS = dict(IL=17, WI=55, MI=26, IN=18, OH=39, NY=36, NJ=34, PA=42, MA=25, FL=12, GA=13, TN=47, LA=22, TX=48, CO='08', UT=49, AZ='04', NV=32, CA='06', OR=41, WA=53, MN=27, MO=29)
ISO, ROW = 'USA', 46


def main():
    s = ground(); sheet(s, 'full', subtitle='Latest first'); g = s.snapshot().copy(); c = s.c; L = order(); n = L.index(ISO)
    D = {}
    for q in BY[ISO]: D.setdefault(q['state'], []).append(q)
    assert len(D) == 23
    yr = {k: max(max(q['years']) for q in v) for k, v in D.items()}
    S = sorted(D, key=lambda k: (k != 'IL', -yr[k], -len(D[k]), SN[k])); print([(k, yr[k], len(D[k])) for k in S])
    y0 = 281; y = y0 + BAR + GAP
    with clip_sheet(s, 'full'):
        bar(s, y0, L[n - 1]); c.drawPath(rrect(X, y, W, 900, 28), paint(COL['NA']))
        big(s, NAME[ISO], 32, y + 43, 26.5); mid(s, '66 cities · first 2014, latest 2025', 32, y + 68, 15, weight='semibold')
        # 50 ticks, one a state: 23 filled
        big(s, '23 of 50 states', 32, y + 100, 18)
        p = (244 - 32 + 1.7) / 50
        for j in range(50): c.drawRect(skia.Rect.MakeXYWH(32 + j * p, y + 110, p - 1.7, 12), paint(INK, 1 if j < 23 else .22))
        # the way to the states map
        yy = y + 134; rule(s, 32, 370, yy); passport_button(s, 44, yy + 22.5, 30); mid(s, 'See the states map in your passport', 68, yy + 28, 16, weight='semibold')
        icon(s, 'caret-right', 364, yy + 22.5, 13, INK); yy += 46
        for j, k in enumerate(S):
            if yy > 880: break
            rule(s, 32, 370, yy); cy = yy + ROW / 2; rings, _, (rw, rh) = state_shape(str(FIPS[k]), []); z = min(28 / rw, 28 / rh)
            c.drawPath(shape(rings, 46, cy, z), paint(INK)); s.changed()
            mid(s, SN[k], 72, cy + 6.2, 18, weight='semibold'); mid(s, ncity(len(D[k])), 296, cy + 5.8, 16, align='right')
            mid(s, 'Home' if k == 'IL' else str(yr[k]), 370, cy + 5.8, 16, align='right', weight='semibold' if k == 'IL' else 'medium'); yy += ROW
        bar_sticker(s, y0, L[n - 1]); sticker(s, ISO, 323, y + 58, 126, 4, maxw=104)
    fade(s, g, 836, 866); save(s, OUT + '03-united-states.png')


if __name__ == '__main__': main()
