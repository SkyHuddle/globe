"""Round 4, grouping, near: the same map part-way in on the eastern United States, groups split.  python3 /home/user/v2/screens9/r4_02_grouping_near.py [out.png]"""
import sys; sys.path.insert(0, '/home/user/v2')
from kit import *
from screens.r4_01_grouping_far import draw

OUT = '/home/user/v2/out/v9/v3/round4/02-grouping-near.png'
CAMERA = dict(cx=603, cy=1400, radius=4500, lat0=35.6, lon0=-80.2, roll_deg=5)


def shade(s, h=190):
    """A soft dark fall under the clock and counts, where the black of space no longer is."""
    p = skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, h)], [skia.ColorSetARGB(a, 4, 12, 26) for a in (225, 190, 0)], [0, .62, 1]))
    s.c.drawRect(skia.Rect.MakeXYWH(0, 0, 402, h), p); s.changed()


if __name__ == '__main__':
    draw(CAMERA, sys.argv[1] if len(sys.argv) > 1 else OUT, before=shade)
