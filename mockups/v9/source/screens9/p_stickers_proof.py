"""Proof: every sticker large on the page's paper, now (style_b as it is) and proposed (p_stickers_vinyl). p_stickers_proof.py now|new out.png px key..."""
import sys; sys.path[:0] = ['/home/user/v2/screens9', '/home/user/v2/stickers9']
import numpy as np, skia
from concurrent.futures import ProcessPoolExecutor
def one(a):
    mode, k, px = a
    if mode == 'new': import p_stickers_vinyl as V
    else: import vinyl as V
    s = skia.Surface(int(px * 1.34), int(px * 1.5)); c = s.getCanvas(); c.clear(0xFFF6F1E7); z = px / 112; c.scale(z, z); V.draw(c, k, px * .67 / z, px * .75 / z, 112)
    return s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]
if __name__ == '__main__':
    from PIL import Image
    mode, out, px, ks = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4:]
    if ks == ['all']: import vinyl; ks = vinyl.COUNTRIES + vinyl.EXTRA
    with ProcessPoolExecutor(3) as p: I = list(p.map(one, [(mode, k, px) for k in ks]))
    n = min(5, len(ks)); R = [np.concatenate(I[i:i + n] + [np.full_like(I[0], 246)] * (n - len(I[i:i + n])), 1) for i in range(0, len(I), n)]; Image.fromarray(np.concatenate(R, 0)).save(out)
