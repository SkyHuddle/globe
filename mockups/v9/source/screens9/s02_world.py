"""Screen 02, World: the dark planet lit by one person's cities, with last year's Lisbon standing on it.
cd /home/user/v2 && python3 screens/s02_world.py [out.png]"""
import sys; sys.path.insert(0, '/home/user/v2')
import numpy as np, skia
from PIL import Image
from kit import *
from scenes.globe2 import Globe
from scenes.world_data import cities, stops

CAMERA = dict(cx=648, cy=1395, radius=1020, lat0=31.5, lon0=-56, roll_deg=23)
# small hard points, bright enough to clip towards white as a lamp does; their pools break on the relief
LIGHT = dict(core=1.28, light_gain=2.1, pool_gain=3.0, pool_h=.0085, stop_gain=.7, relief=1.8, texture=.9)
PHOTOS = '/home/user/v2/assets/photos2/'


def lisbon():
    """The viewpoint picture as 3:4, framed to keep the whole pine and little of the wall; opened up a third of a stop."""
    a = np.asarray(Image.open(PHOTOS + 'viewpoint-dusk.png').convert('RGB'))[212:1820].astype(np.float32) / 255
    a = a ** (1 / 1.18); a = np.clip(a * 1.06, 0, 1)
    return skia.Image.fromarray(np.dstack([(a * 255 + .5).astype(np.uint8), np.full(a.shape[:2], 255, np.uint8)]).copy(), colorType=skia.ColorType.kRGBA_8888_ColorType)


def main(out='/mnt/project-files/mockups/v2/02-world.png'):
    s = Screen(); g = Globe(1206, 2622, **CAMERA); by = {c['name']: c for c in cities()}
    s.blit(g.render(cities(), stops(), **LIGHT), 0, 0)
    at = lambda n: (by[n]['lat'], by[n]['lon'])
    for n in ('Lisbon', 'London', 'Chicago', 'New York', 'Mexico City', 'Cusco', 'Rio de Janeiro'): print(n, [round(v / 3) for v in g.project(*at(n))[:2]])

    # prints are placed in pixels
    s.c.save(); s.c.scale(1 / 3, 1 / 3)
    small = g.standing_print(s.c, skia.Image.open(PHOTOS + 'recent-place.png'), *at('Cusco'), 200, offset=(74, -56), side=1, dim=.88)
    big = g.standing_print(s.c, lisbon(), *at('Lisbon'), 620, offset=(-108, 470), side=-1, spill=.2)
    s.c.restore(); s.changed()
    print('prints, pt', [[round(v / 3) for v in r] for r in (small, big)])

    # the doorway: a caption hung from the print's own left edge
    x, y = round(big.left() / 3), big.bottom() / 3 + 30
    print('contrast', dict(ago=round(contrast_ratio(s, x, y - 12, 130, 14, T.TEXT_2), 1), city=round(contrast_ratio(s, x, y + 8, 120, 28), 1), time=round(contrast_ratio(s, x, y + 46, 70, 16), 1)))
    text(s, 'One year ago today', x, y, size=15, color=T.TEXT_2)
    text(s, 'Lisbon', x, y + 35, size=34, width='semiexpanded', weight='semibold', tracking_em=-.01)
    w = text(s, '5:42 PM', x, y + 61, size=20, width='condensed', weight='medium')
    icon(s, 'caret-right', x + w + 9, y + 54.4, 13, T.TEXT_2, weight='bold')

    print('labels', round(contrast_ratio(s, 16, 762, 370, 14, T.TEXT_2), 1), 'title', round(contrast_ratio(s, 16, 74, 120, 18), 1))
    time_line(s, ticks=sample.life_ticks(), labels=sample.year_labels(), graduations=sample.year_graduations(),
              mark=t_date(sample.TODAY, sample.LIFE0, sample.LIFE1))
    text(s, '19 countries', T.MARGIN, 90, size=17, weight='semibold')
    glass_button(s, 'dots-three', 364); tab_bar(s, 0)
    status_bar(s); home_indicator(s)
    print(s.save(out))


if __name__ == '__main__':
    main(*sys.argv[1:])
