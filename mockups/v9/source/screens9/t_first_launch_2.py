"""First launch 2 (tabs version), home lands: one country, one state, one city; the wall has just come to rest under it.  python3 t_first_launch_2.py"""
from t_first_launch_common import *
from scenes.globe4b import _state_rings
from r2_04_zoom_country import halo_text

R = 318; TOP = 138
CAMERA = dict(cx=603, cy=(TOP + R) * 3, radius=R * 3, lat0=20, lon0=-93, roll_deg=0)
WASH, HOME = '#FF8D7E', 0xFFF23A30


def main():
    import scenes.globe4b as G; G.SHADE['USA'] = WASH
    s = Screen(); g, px = globe(CAMERA, ('USA',)); blit(s, px)
    p = skia.Path(); p.setFillType(skia.PathFillType.kEvenOdd)
    for poly in _state_rings('IL'):
        for r in poly: p.addPoly([skia.Point(*(float(v) / 3 for v in g.project(la, lo)[:2])) for lo, la in r], True)
    s.c.drawPath(p, paint(HOME, .93)); s.c.drawPath(p, paint(T.WHITE, stroke=1.7)); s.changed()
    x, y, *_ = g.project(41.88, -87.63); marker(s, x / 3, y / 3, 40); s.changed()
    halo_text(s, 'Chicago', x / 3 + 19, y / 3 - 20, 20, width='semiexpanded')
    fade(s, 440, 556, 0, 1); black(s, 555.6, 874)
    counts_row(s, (('1', 'country'), ('1', 'state'), ('1', 'city')))
    text(s, 'Where have you been?', 201, PEEK - 3 * (H + GAP) - 19, align='center', **HEAD)
    wall(s, PEEK - 3 * (H + GAP), FIRST30, {'United States'}); foot(s, 'Next: US states'); finish(s, '02-home-lands.png')


if __name__ == '__main__': main()
