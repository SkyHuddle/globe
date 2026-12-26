"""Change 4: the sticker in your hand, at a better moment. It hangs over the middle of the page, a little larger; its place at the foot is whole and lit; the stickers already in step back; no touch ring.
python3 p_stickers_hand.py          alone, on today's wall     |     python3 p_stickers_hand.py all     with changes 1 and 2 as well"""
from p_stickers_common import *
import q_stick_it_in_common as S
HAND, FOLD = ('australia', 198, 432, 158, 7), (.205, -.19, -29); STEP_BACK = .38      # how much of the paper lies over the stickers that are in
def page_(A, new):
    if new:
        keep = S.figure_line; S.figure_line = lambda *a, **k: None
        try: s = S.page(20, bare=True); header_count(s, 20)
        finally: S.figure_line = keep
    else: s = S.page(20, bare=True)
    c = s.c; clip = rrect(PX0, PY0, PW, PH, (4, 14, 14, 4)); c.save(); c.clipPath(clip, True); wall(c, A, ('australia',))
    X = skia.Path()                                              # the wash follows the stickers' own outlines, so the bare paper keeps its print
    for k, x, y, w, t in A:
        if k == 'australia': continue
        p = skia.Path(outline(k, w + 5)); m = skia.Matrix(); m.setRotate(t); m.postTranslate(x, y); p.transform(m); X.addPath(p)
    X.setFillType(skia.PathFillType.kWinding); c.drawPath(X, paint(CREAM, STEP_BACK, blur=1.2)); c.restore(); s.changed()
    S.space_for(s, *S.slot(A), 'Australia', lit=True)
    S.card(s, 'Let go to stick it in', 'Or put it back here', button=None, stickers=(), hole=S.HOLE); return s
def moment(name, new=False):
    if new: use_new(); S.K0.body = S.B0.body = K_.body; Q_ = lambda k: skia.Image.open(CA + f'big_{k}.png'); S.big = lambda k: trim(CA + f'big_{k}.png')
    A = wall_air() if new else [tuple(q) for q in S.wall20()]
    save(page_(A, new), name, dot=2, over=lambda c: S.held(c, *HAND, fold=FOLD, high=1.15, r=.1, stop=150))
@lru_cache(None)
def trim(f):
    a = skia.Image.open(f).toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType).copy(); al = a[..., 3].astype(np.float32); a[..., 3] = (np.clip((al - 150) / 100, 0, 1) * 255).astype(np.uint8); return skia.Image.fromarray(np.ascontiguousarray(a), colorType=skia.kRGBA_8888_ColorType).withDefaultMipmaps()
if __name__ == '__main__':
    if 'all' in sys.argv: moment('after-stick-it-in-02-with-new-wall.png', True)
    else: moment('after-stick-it-in-02-in-your-hand.png'); sheet(V8 + 'stick-it-in/02-in-your-hand.png', OUTT + 'after-stick-it-in-02-in-your-hand.png', 'ba-in-your-hand.png')
