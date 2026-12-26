"""Round 4: '23 states' tapped on the Map tab; a sheet brings up that part of the passport.
python3 /home/user/v2/screens9/r4_04_tap_count.py [out.png]"""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9']
import stickers
from kit import *
from kit import nav
from scenes.globe4b import Globe, STATES
from scenes.world_data import cities, COUNTRIES
from screens import r3_01_map as base
import v3_02_passport_refined as P

OUT = '/home/user/v2/out/v9/v3/round4/04-tap-count.png'
SEL, TOP, BLOCK, TH = 1, 436, 460, 33          # selected count; sheet top; block top; state tile height


def counts(s, y=98, step=116):
    nav.dark_glass(s, 201 - 47, 53, 94, 74, rt=22, tint=.10, shadow=0)
    s.c.drawPath(rrect(201 - 47, 53, 94, 74, 22), paint(T.WHITE, .13)); s.changed()
    for i, (n, word) in enumerate(base.COUNTS):
        x = 201 + (i - 1) * step; col = T.WHITE if i == SEL else T.rgba(T.WHITE, .55)
        text(s, n, x, y, size=44, width='semiexpanded', weight='bold', tracking_em=-.025, align='center', color=col)
        text(s, word, x, y + 20, size=16, width='semiexpanded', weight='semibold', tracking_em=-.005, align='center', color=col)


def main(out=OUT):
    g = Globe(1206, 2622, **base.CAMERA); s = Screen(); s.blit(g.render([k for k, *_ in COUNTRIES], STATES), 0, 0)
    pins = [g.project(c['lat'], c['lon']) for c in cities() if c['name'] in base.NAMES]
    for x, y, vis, _ in sorted(pins, key=lambda p: p[1]):
        if vis: base.marker(s, x / 3, y / 3)
    s.c.drawRect(skia.Rect.MakeWH(402, 874), paint(T.BLACK, .32)); s.changed()
    counts(s)
    nav.dark_glass(s, 0, TOP, 402, 874 - TOP + 60, rt=36, rb=0, blur=22, tint=.52, shadow=.40)
    s.c.drawPath(capsule(201 - 18, TOP + 8, 36, 5), paint(T.WHITE, .42))
    y1 = P.us_states(s, BLOCK, TH)                                            # the passport's own block, taller tiles
    stickers.draw(s.c, 'chicago', 357.5, y1 - 38, 72, tilt_deg=6); s.changed()
    cy = (y1 + 846) / 2
    text(s, 'Open in Passport', 24, cy + 5.3, size=15, weight='semibold', color=T.WHITE)
    icon(s, 'caret-right', 372, cy, 13, T.rgba(T.WHITE, .7))
    print('block', BLOCK, y1, 'row', cy); nav.report()
    status_bar(s); home_indicator(s); print(s.save(out))


if __name__ == '__main__':
    main(*sys.argv[1:])
