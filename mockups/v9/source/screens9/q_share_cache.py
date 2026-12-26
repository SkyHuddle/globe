"""Each vinyl sticker once, 720 px wide, no shadow, straight alpha; plus its low-res masks. -> out/v9/share/st_<key>.png"""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/stickers9']
import os, numpy as np, vinyl
from PIL import Image
OUT = '/home/user/v2/out/v9/share/'
for k in vinyl.COUNTRIES + vinyl.EXTRA:
    f = OUT + f'st_{k}.png'
    if os.path.exists(f): continue
    m = vinyl._MOD[k]; r = getattr(m, 'render', None) or vinyl.style_b.render
    a, ox, oy = r(k, 1, 360)                                 # drawn at twice the size: 720
    al = a[..., 3]; body = np.clip((al - .75) / .22, 0, 1)
    rgb = a[..., :3] / np.maximum(al, 1e-4)[..., None]
    im = np.dstack([np.clip(rgb, 0, 1), body]); ys, xs = np.where(body > .5)
    im = im[ys.min() - 4:ys.max() + 5, xs.min() - 4:xs.max() + 5]
    Image.fromarray((im * 255 + .5).astype(np.uint8), 'RGBA').save(f); print(k, im.shape, m.__name__)
