"""2: in your hand. The sticker hangs over the middle of the page, one corner curling back; its place at the foot is whole and lit, and the stickers that are in step back
under a veil of the page's own paper. No touch ring: the curl and the falling shadow say it. Letting go anywhere on the page sends it home, or back to its paper."""
from q_stick_it_in_common import *
HAND, FOLD = ('australia', 198, 432, 158, 7), (.205, -.19, -29); STEP_BACK = .38      # how much paper lies over the stickers that are in
def under():
    A = wall20(); s = page(20, bare=True); c = s.c; wall(c, A, ('australia',)); veil = skia.Path()
    for k, x, y, w, t in A:                                      # it follows the stickers' own outlines, so the bare page keeps its print
        if k == 'australia': continue
        p = skia.Path(outline(k, w + 5)); m = skia.Matrix(); m.setRotate(t); m.postTranslate(x, y); p.transform(m); veil.addPath(p)
    veil.setFillType(skia.PathFillType.kWinding); c.save(); c.clipPath(EDGE, True); c.drawPath(veil, paint(CREAM, STEP_BACK, blur=1.2)); c.restore(); s.changed()
    space_for(s, *slot(A), lit=True); card(s, 'Let go to stick it in', 'Or put it back here', button=None, stickers=(), hole=HOLE); return s
if __name__ == '__main__': end8(under(), '02-in-your-hand.png', dot=2, over=lambda c: held(c, *HAND, fold=FOLD, high=1.15, r=.1, stop=150))
