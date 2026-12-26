"""The wall's stickers, made once: Japan and USA without the small white fold their first drawing had (a fold now only ever means "this one has a photo"),
and Portugal with its photo looking out of the folded corner. -> out/v9/passport/flat_<key>.png (900 px, the sticker 600, as outline_of() expects), fold_portugal.png; out/v9/share/flat_<key>.png
python3 q_passport_flat.py"""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9']
import numpy as np, skia
from PIL import Image
O, S = '/home/user/v2/out/v9/passport/', '/home/user/v2/out/v9/share/'
def seat(im, w, h, W, box, f, N=900):
    """im: w x h points, holding a sticker W wide in its middle -> the square cache every wall reads, the sticker where the old picture had it."""
    z = N / 1.5; x0, y0, x1, y1 = [(v + .75) * z for v in box]; q = (x1 - x0) / W; s = skia.Surface.MakeRaster(skia.ImageInfo.Make(N, N, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType)); c = s.getCanvas(); c.clear(0)
    c.drawImageRect(im, skia.Rect.MakeXYWH((x0 + x1) / 2 - w * q / 2, (y0 + y1) / 2 - h * q / 2, w * q, h * q), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)); s.makeImageSnapshot().save(f, skia.kPNG); print(f)
if __name__ == '__main__':
    import c_passport_common as K
    raw = K.body
    def box(k): a = raw(k).toarray()[..., 3] > 128; n = a.shape[0]; ys, xs = np.nonzero(a.any(1))[0], np.nonzero(a.any(0))[0]; return [v / n * 1.5 - .75 for v in (xs[0], ys[0], xs[-1] + 1, ys[-1] + 1)]
    import q_sticker_photo_7 as P
    for k in ('japan', 'united_states'):
        a = P.front_rgba(k); p = a.astype(np.float32); p[..., :3] *= p[..., 3:] / 255; seat(P.to_image(p.round().astype(np.uint8), True), a.shape[1], a.shape[0], a.shape[1], box(k), O + f'flat_{k}.png'); seat(P.to_image(p.round().astype(np.uint8), True), a.shape[1], a.shape[0], a.shape[1], box(k), '/home/user/v2/out/v9/app-store/' + f'flat_{k}.png', 1500)
        i = Image.fromarray(np.dstack([p, ])[..., :].round().astype(np.uint8)); h = round(a.shape[0] * 720 / a.shape[1]); q = np.dstack([np.asarray(Image.fromarray(p[..., j]).resize((720, h), Image.LANCZOS)) for j in range(4)]); al = np.clip(q[..., 3:], 0, 255); q = np.dstack([np.clip(q[..., :3] / np.maximum(al, 1) * 255, 0, 255), al]); Image.fromarray(np.pad(q, ((4, 4), (4, 4), (0, 0))).round().astype(np.uint8), 'RGBA').save(S + f'flat_{k}.png')
    b, q = P.peek('portugal'); seat(q.img, q.w, q.h, b.W, box('portugal'), O + 'fold_portugal.png')
