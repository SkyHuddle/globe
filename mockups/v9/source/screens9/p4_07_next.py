"""Booklet page 8, the next page: empty, waiting.  python3 /home/user/v2/screens9/p4_07_next.py [out.png]"""
from p4_booklet_common import *

OUT = '/home/user/v2/out/v9/v3/booklet/07-page-next.png'
QUIETLINE = T.mix(CREAM, COVER, .78); GHOST = T.mix(CREAM, COVER, .24)      # the booklet's cobalt, thinned: 3:1 for the lines, a whisper for the numeral
SPOTS = [('circle', 226, 378, 224, -6), ('square', 114, 530, 132, -10), ('shield', 282, 550, 126, 8)]       # shape, centre, width, tilt; first one lies on top

def placed(kind, cx, cy, w, tilt):
    p = C.SHAPES[kind][0](); k = w / p.getBounds().width(); m = skia.Matrix(); m.setScale(k, k); m.postRotate(tilt); m.postTranslate(cx, cy); q = skia.Path(); p.transform(m, q); return q

def dashed(c, path, on=8.5, off=6.0, w=1.8):
    """Dashes cut so a whole number fits the outline: no short one at the seam."""
    n = skia.PathMeasure(path, False).getLength(); k = n / round(n / (on + off)) / (on + off); p = paint(QUIETLINE, stroke=w); p.setPathEffect(skia.DashPathEffect.Make([on * k, off * k], 0)); c.drawPath(path, p)

def main(out=OUT):
    s = new_screen(); c = s.c; x0, y0, x1, y1 = page_frame(s, 8)
    b0 = title_line(s, 'Next stop'); put(s, 'Your 20th country goes here', x0, y0 + 42, font(14, 100, 600), SOFT)
    ratio('title', INK, CREAM); ratio('line', SOFT, CREAM); ratio('outline', QUIETLINE, CREAM)
    done = []
    for spec in SPOTS:
        p = placed(*spec); c.save()
        for q in done: c.clipPath(q, skia.ClipOp.kDifference, True)
        dashed(c, p); c.restore(); done.append(skia.Op(p, C.stroke_of(p, 10), skia.kUnion_PathOp))
    # the poster's numeral, not printed yet
    _, cx, cy, w, tl = SPOTS[0]; c.save(); c.translate(cx, cy); c.rotate(tl); f = size_to('20', w * .66, 89, 800); b = ink_bounds('20', f)
    y = -(b.top() + b.bottom()) / 2; put(s, '20', 0, y, f, GHOST, 'c')
    q = skia.Path(); x = -(b.left() + b.right()) / 2
    for g, w_ in zip(f.textToGlyphs('20'), (0, f.measureText('2'))): q.addPath(f.getPath(g), x + w_, y)
    dashed(c, q, 5.5, 4.0, 1.8); c.restore()
    # how
    f = font(13, 100, 600); by = y1; put(s, 'Tap', x0, by, f, INK); x = x0 + ink_bounds('Tap', f).width() + 5; r = 9; my = by - 13 * CAP / 2
    c.drawCircle(x + r, my, r, paint(INK)); p = paint(CREAM, stroke=2)
    c.drawLine(x + r - 4, my, x + r + 4, my, p); c.drawLine(x + r, my - 4, x + r, my + 4, p); put(s, 'to add a place', x + 2 * r + 5, by, f, INK)
    finish(s, out)

if __name__ == '__main__': main(*sys.argv[1:])
