"""Version 3, the light Map screen.  python3 /home/user/v2/screens9/v3_01_map_light.py [out.png] [framing a|b|c] [auto|none|blank]"""
import sys; sys.path.insert(0, '/home/user/v2')
import numpy as np
from kit import *
from kit import nav, nav3
from scenes.globe5 import Globe, MAP, STATES, pick_pins
from scenes.world_data import cities, city, COUNTRIES

OUT = '/home/user/v2/out/v9/v3/01-map.png'
INK = 0xFF15171A
FRAMINGS = dict(a=MAP, b=dict(cx=603, cy=1420, radius=700, lat0=30, lon0=-52, roll_deg=10), c=dict(cx=570, cy=1560, radius=930, lat0=34, lon0=-60, roll_deg=16))


# (key, x, y, size, tilt): centres in pt, tuned to framing a. ANCHORS: the place each belongs to, for the hairline.
STICKER_SPOTS = [('reykjavik', 233, 249, 64, -5), ('lisbon', 303, 404, 76, 4), ('chicago', 184, 446, 72, -4), ('mexico_city', 49, 552, 68, 5), ('cusco', 112, 650, 66, -6)]
ANCHORS = {'reykjavik': 'Reykjavík', 'lisbon': 'Lisbon', 'chicago': 'Chicago', 'mexico_city': 'Mexico City', 'cusco': 'Cusco'}


def leader(s, g, key, x, y):
    """Hairline from a sticker's centre to its place; draw it before the sticker."""
    c = city(ANCHORS[key]); a, b, *_ = g.project(c['lat'], c['lon']); a, b = a / 3, b / 3; n = max(np.hypot(x - a, y - b), 1); k = 4.2 / n
    for w, col in ((2.6, T.rgba(0xFF0B2A4A, .42)), (1.4, T.WHITE)): s.c.drawLine(float(a + (x - a) * k), float(b + (y - b) * k), float(x), float(y), paint(col, stroke=w))
    s.changed()


def light_glass(s, x, y, w, h, tint=.34, shadow=.34, **k):
    """The kit's dark glass, seated for a bright table: an ink-blue body instead of grey, and a soft cool shadow below instead of a dark halo."""
    p = rrect(x + 3, y + 9, w - 6, h - 4, (h - 4) / 2, smooth=0)
    s.c.drawPath(p, paint(T.rgba(0xFF1B3A5C, .30), blur=11)); s.changed(); old = nav.BODY
    nav.BODY = np.array([0x0C, 0x1A, 0x2E], np.float32) / 255
    try: nav.dark_glass(s, x, y, w, h, tint=.52 if tint > .2 else tint, shadow=.07, **k)
    finally: nav.BODY = old
    if w > h:                                                                                  # the bright table shining up through the thick lower edge, and window light along the top
        s.c.save(); s.c.clipPath(capsule(x + .8, y + .8, w - 1.6, h - 1.6), True)
        s.c.drawRect(skia.Rect.MakeXYWH(x, y + h - 11, w, 11), paint(shader=linear(0, y + h - 11, 0, y + h, [0x00CFE4FA, 0x4CCFE4FA]))); s.c.drawRect(skia.Rect.MakeXYWH(x, y, w, 20), paint(shader=linear(0, y, 0, y + 20, [0x18FFFFFF, 0x00FFFFFF])))
        s.c.restore(); s.changed()


nav3.dark_glass = light_glass                                                                  # in this script only


def counts(s):
    """19 countries, 23 states. One tappable group; it opens the Passport tab."""
    n = dict(size=48, width='semiexpanded', weight='bold', tracking_em=-.02, color=INK); w = dict(size=17, width='semiexpanded', weight='semibold', color=INK); x = 20
    for v, word in (('19', 'countries'), ('23', 'states')):
        wide = max(measure(v, **{k: q for k, q in n.items() if k != 'color'}), measure(word, **{k: q for k, q in w.items() if k != 'color'}))
        print(word, 'contrast', round(float(contrast_ratio(s, x, 74, wide, 62, INK)), 1))
        text(s, v, x, 108, **n); text(s, word, x + 1, 131, **w); x += wide + 28
    print('chevron contrast', round(float(contrast_ratio(s, x - 22, 119, 14, 14, 0xFF5B6470)), 1)); icon(s, 'caret-right', x - 28 + 13, 125.6, 12, 0xFF5B6470)


def blank(s, key, x, y, size, tilt):
    """Test only: an empty die-cut shape, to judge the spots."""
    c = s.c; c.save(); c.translate(x, y); c.rotate(tilt); p = rrect(-size / 2, -size / 2, size, size, size * .26)
    c.drawPath(rrect(1 - size / 2, 3 - size / 2, size, size, size * .26), paint(T.rgba(0xFF0B2A4A, .35), blur=3)); c.drawPath(p, paint(T.WHITE)); c.drawPath(rrect(3 - size / 2, 3 - size / 2, size - 6, size - 6, size * .22), paint(0xFFE6ECF2)); c.restore(); s.changed()


def stuck(s, g):
    """The illustrated stickers at STICKER_SPOTS. False when the module is not there yet."""
    try:
        import stickers; have = [q for q in STICKER_SPOTS if q[0] in stickers.KEYS]
    except Exception as e: print('no stickers yet:', repr(e)[:90]); return False
    for key, x, y, *_ in have: leader(s, g, key, x, y)
    for key, x, y, size, tilt in have: stickers.draw(s.c, key, x, y, size, tilt_deg=tilt)
    s.changed(); print('stickers:', ', '.join(q[0] for q in have)); return bool(have)


def main(out=OUT, framing='a', stickers='auto'):
    s = Screen(); g = Globe(1206, 2622, **FRAMINGS[framing]); pins = pick_pins(g, cities(), gap=74, keep=('Chicago', 'Lisbon')); print(len(pins), 'pins')
    s.blit(g.render([k for k, *_ in COUNTRIES], STATES, pins), 0, 0)
    if stickers == 'blank':
        for key, x, y, *_ in STICKER_SPOTS: leader(s, g, key, x, y)
        for spot in STICKER_SPOTS: blank(s, *spot)
    if stickers == 'auto': stuck(s, g)
    counts(s); nav3.tab_bar3(s, 0); nav3.add_button(s); nav3.report()
    status_bar(s, dark_content=True); home_indicator(s, dark_content=True); print(s.save(out))


if __name__ == '__main__':
    main(*sys.argv[1:])
