"""The second-pass stickers in the three formats the app's screens read: wall (900 px square, sticker 600), big (1350, 900), share and photo (720 / 1420 wide, no shadow).
-> out/v9t/stickers/cache/. p_stickers_cache.py [key...]"""
import sys, os; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
import numpy as np, skia
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
D = '/home/user/v2/out/v9t/stickers/cache/'
def one(k):
    import p_stickers_vinyl as V
    for n, z in (('st', 3), ('big', 5)): s = skia.Surface(300 * z, 300 * z); c = s.getCanvas(); c.clear(0); c.scale(z, z); V.draw(c, k, 150, 150, 200); s.makeImageSnapshot().save(D + f'{n}_{k}.png', skia.kPNG)
    for n, w in (('share', 720), ('hi', 1420)):
        a, _, _ = V.B.render(k, 1, w / 2); al = a[..., 3]; body = np.clip((al - .75) / .22, 0, 1); im = np.dstack([np.clip(a[..., :3] / np.maximum(al, 1e-4)[..., None], 0, 1), body]); ys, xs = np.where(body > .5); im = im[ys.min() - 4:ys.max() + 5, xs.min() - 4:xs.max() + 5]; Image.fromarray((im * 255 + .5).astype(np.uint8), 'RGBA').save(D + f'{n}_{k}.png')
    return k
if __name__ == '__main__':
    import vinyl; os.makedirs(D, exist_ok=True)
    with ProcessPoolExecutor(3) as p: print(list(p.map(one, sys.argv[1:] or vinyl.COUNTRIES + vinyl.EXTRA)))
