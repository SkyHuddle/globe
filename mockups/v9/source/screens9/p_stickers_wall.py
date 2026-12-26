"""Change 1: the Countries page with air. Title and count share one line; the 48 points saved go to the rows. Stickers keep their size; no rim touches another."""
from p_stickers_common import *
def fold_portugal():
    """Portugal with its photo's corner, as q_passport_flat.py makes it, from the second-pass sticker."""
    import q_sticker_photo_common as C; C.TMPP = CA; import q_sticker_photo_7 as P, q_passport_flat as F
    K_.body = B_.body = new_body; a = new_body('portugal').toarray()[..., 3] > 128; n = a.shape[0]; ys, xs = np.nonzero(a.any(1))[0], np.nonzero(a.any(0))[0]; box = [v / n * 1.5 - .75 for v in (xs[0], ys[0], xs[-1] + 1, ys[-1] + 1)]
    b, q = P.peek('portugal'); F.seat(q.img, q.w, q.h, b.W, box, CA + 'fold_portugal.png')
def countries(n=19, skip=('australia',), layout='air'):
    s = page8(2); header_count(s, n); wall(s.c, wall_air(layout), skip); s.changed(); return s
if __name__ == '__main__':
    import os
    if 'fold' in sys.argv or not os.path.exists(CA + 'fold_portugal.png'): fold_portugal()
    use_new(); save(countries(), 'after-passport-03-countries.png'); sheet(V8 + 'passport/03-countries.png', OUTT + 'after-passport-03-countries.png', 'ba-sticker-page.png')
