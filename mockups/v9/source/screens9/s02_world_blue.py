"""Screen 02, World, on the blue Earth: the planet in the real light of 9:41 AM in Chicago, December 24, 2026.
Night and the first lights at the top, the print of last year's Lisbon on the terminator, open ocean under the controls.
cd /home/user/v2 && python3 screens/s02_world_blue.py [out.png]       (s02_world.py keeps the dark version)"""
import sys; sys.path.insert(0, '/home/user/v2')
import numpy as np, skia
from PIL import Image
from kit import *
from kit.glass import glass_capsule, TABS
from scenes.globe3 import Globe, HOME
from scenes.world_data import cities, stops

WHEN = HOME['when']                                                            # Dec 24, 2026, 15:41 UTC
CAMERA = dict(cx=590, cy=1740, radius=1270, lat0=42, lon0=-42, roll_deg=9)
LOOK = dict(night=.52, core=1.4)                                               # moonlit ice held back so the lights and the print lead
PHOTOS = '/home/user/v2/assets/photos2/'
SOFT = T.rgba(T.WHITE, .88)                                                    # secondary text over the sea


def lisbon():
    """The viewpoint picture as 3:4, framed to keep the whole pine and little of the wall; opened up a third of a stop."""
    a = np.asarray(Image.open(PHOTOS + 'viewpoint-dusk.png').convert('RGB'))[212:1820].astype(np.float32) / 255
    a = a ** (1 / 1.18); a = np.clip(a * 1.06, 0, 1)
    return skia.Image.fromarray(np.dstack([(a * 255 + .5).astype(np.uint8), np.full(a.shape[:2], 255, np.uint8)]).copy(), colorType=skia.ColorType.kRGBA_8888_ColorType)


def calm_sunrise(px):
    """Snow at sunrise comes out of the renderer as strong an orange as the interface mark. Only those pixels (red far above
    blue, in the band of the terminator, so the Sahara keeps its sand) are taken towards rose, as low sun on snow looks from above, so orange keeps its one job."""
    a = px.astype(np.float32); k = (np.clip((a[..., 0] - a[..., 2] - 62) / 60, 0, 1) * .62 * np.clip((1650 - np.arange(a.shape[0], dtype=np.float32)) / 150, 0, 1)[:, None])[..., None]
    lum = a @ np.array([.2126, .7152, .0722], np.float32)
    return np.clip(a * (1 - k) + lum[..., None] * np.array([1.20, .93, .93], np.float32) * k, 0, 255).astype(np.uint8)


def tabs(s, selected=0, soft=.88):
    """kit.tab_bar with brighter resting items: 62% white is made for black and fails over daylight sea."""
    n = len(TABS); w = 86 * n + 8; x = (T.W - w) / 2; y, h = T.TAB_Y, T.TAB_H; pw, ph = T.TAB_PILL
    glass_capsule(s, x, y, w, h); step = (w - 8 - pw) / (n - 1)
    s.c.drawPath(capsule(x + 4 + step * selected, y + 4, pw, ph), paint(T.WHITE, .13)); s.changed()
    for i, (label, name) in enumerate(TABS):
        cx = x + 4 + pw / 2 + step * i; col = T.WHITE if i == selected else T.rgba(T.WHITE, soft)
        print('tab', label, 'label', round(contrast_ratio(s, cx - 24, y + 40, 48, 12, col), 1), 'icon', round(contrast_ratio(s, cx - 13, y + 11, 26, 26, col), 1))
        icon(s, name, cx, y + 24.5, 27, col, weight='fill' if name != 'magnifying-glass' else 'bold')
        text(s, label, cx, y + 49.5, size=10, weight='semibold', color=col, align='center', tracking_em=.004)


def main(out='/mnt/project-files/mockups/v2/02-world.png', camera=CAMERA, look=LOOK, height=640, offset=(-548, 330), hours=False, caption=(16, 640)):
    s = Screen(); g = Globe(1206, 2622, **camera, when=WHEN); by = {c['name']: c for c in cities()}
    s.blit(calm_sunrise(g.render(cities(), stops(), **look)), 0, 0)
    at = lambda n: (by[n]['lat'], by[n]['lon'])
    for n in ('Lisbon', 'London', 'Reykjavík', 'Chicago', 'New York'): print(n, [round(v / 3) for v in g.project(*at(n))[:2]], round(g.daylight(*at(n)), 2))

    s.c.save(); s.c.scale(1 / 3, 1 / 3)                                        # prints are placed in pixels
    big = g.standing_print(s.c, lisbon(), *at('Lisbon'), height, offset=offset, side=1)
    s.c.restore(); s.changed(); print('print, pt', [round(v / 3) for v in big])

    # the doorway: hung from the margin, on open sea, its last line level with the foot of the print
    x, y = caption
    m = lambda *a: round(contrast_ratio(s, *a), 1)
    print('ago', m(x, y - 12, 134, 15, SOFT), 'city', m(x, y + 10, 150, 30), 'time', m(x, y + 49, 74, 16))
    text(s, 'One year ago today', x, y, size=15, color=SOFT)
    text(s, 'Lisbon', x + .5, y + 38, size=40, width='semiexpanded', weight='semibold', tracking_em=-.01)
    w = text(s, '5:42 PM', x, y + 64, size=20, width='condensed', weight='medium')
    icon(s, 'caret-right', x + w + 9, y + 57.4, 13, SOFT, weight='bold')

    yr = T.TIMELINE_Y
    print('years', [m(a, yr + 7, 24, 11, SOFT) for a in (16, 95, 189, 282, 362)], 'ticks', m(16, yr - 14, 366, 14, T.rgba(T.WHITE, .80)),
          'mark', m(384, yr - 14, 2, 20, T.ACCENT), 'title', m(16, 74, 120, 18), 'clock', m(40, 22, 60, 18))
    time_line(s, ticks=sample.life_ticks(colored=hours), labels=sample.year_labels(), graduations=sample.year_graduations(),
              mark=t_date(sample.TODAY, sample.LIFE0, sample.LIFE1), color=SOFT)
    text(s, '19 countries', T.MARGIN, 90, size=17, weight='semibold')
    glass_button(s, 'dots-three', 364); tabs(s, 0)
    status_bar(s); home_indicator(s)
    print(s.save(out))


if __name__ == '__main__':
    main(*sys.argv[1:])
