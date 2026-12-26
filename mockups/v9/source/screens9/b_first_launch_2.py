"""First launch 2, home lands: the globe turns to it, one country, one state, one city; the question follows.  python3 b_first_launch_2.py"""
from b_first_launch_common import *
from scenes.globe4b import _state_rings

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
    x, y, *_ = g.project(41.88, -87.63); marker(s, x / 3, y / 3, 40); s.changed(); print('chicago', x / 3, y / 3)
    halo_text(s, 'Chicago', x / 3 + 17, y / 3 - 19, 19, width='semiexpanded')
    fade(s, 430, 545, 0, 1); s.c.drawRect(skia.Rect.MakeLTRB(0, 544.6, 402, 874), paint(T.BLACK)); s.changed()
    counts_row(s, (('1', 'country'), ('1', 'state'), ('1', 'city')))
    text(s, 'Where have you been?', 201, 584, align='center', **HEAD)
    A_ = [1, 1, .74, .46, .24, .1]; wall(s, 606, FIRST30, {'United States'}, alpha=lambda i: A_[min(i, 5)], drop=lambda i: [0, 0, 3, 9, 18, 30][min(i, 5)])
    finish(s, '02-home-lands.png')


from r2_04_zoom_country import halo_text
if __name__ == '__main__': main()
