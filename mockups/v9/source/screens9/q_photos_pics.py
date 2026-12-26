"""Small square crops of the stand-in pictures in assets/photos2, so that one trip's rows do not all show the same thing. Nothing here is a real photo.
pic(name) -> skia.Image, 3:4 or square crop at good size.  python3 q_photos_pics.py = contact sheet"""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
import functools
import numpy as np, skia
from PIL import Image, ImageEnhance
A = '/home/user/v2/assets/photos2/'
R, V, T_, C19, C23, C22, C24 = 'recent-place', 'viewpoint-dusk', '../../out/v9/sticker-photo/lisbon-tram', 'cafe-2019-09-14', 'cafe-2023-05-06', 'cafe-2025-12-22', 'cafe-2025-12-24'
NEW = ('andes', 'reeds', 'minaret', 'lake', 'harbour', 'lighthouse', 'wing', 'jet', 'beach', 'door', 'boats', 'hilltown')      # v9: twelve scenes of their own (q_photos_scenes.py), whole
# the Lisbon street is v9's own (softer sun; made by the sticker-photo folder), so that one photo looks the same on every screen
# name: file, centre x, centre y, side (all as a share of the picture's width), then grade: warmth, brightness, colour
PICS = dict(
    peak=(R, .50, .52, .84, 0, 1.02, 1.05), terraces=(R, .66, 1.05, .56, .02, 1.12, 1.3), cliff=(R, .52, .72, .5, .03, 1.0, .9), sky=(R, .80, .13, .26, -.02, 1.08, .9), whole=(R, .5, .62, .96, 0, 1.06, 1.2),
    castle=(V, .33, 1.19, .56, .03, 1.45, 1.05), lights=(V, .30, 1.42, .46, .02, 1.5, 1.0), pine=(V, .66, .42, .66, 0, 1.35, 1.1), dusk=(V, .32, .98, .6, 0, 1.4, 1.3), cup=(V, .74, 1.5, .5, 0, 1.6, 1.),
    tram=(T_, .55, .73, .62, 0, 1.03, 1.05), roofs=(T_, .26, .36, .48, 0, 1.05, 1.5), street=(T_, .55, .62, 1., 0, 1.03, 1.0), wall=(T_, .84, .28, .40, .03, 1.1, 1.35),
    tiles=(C19, .68, 1.13, .34, .06, 1.2, 1.2), table=(C24, .52, 1.12, .46, .02, 1.1, 1.05), lamp=(C24, .72, .20, .50, .02, 1.02, 1.0), window=(C23, .78, .52, .44, 0, 1.0, 1.1), coffee=(C19, .52, 1.10, .36, .03, 1.02, 1.05), paper=(C23, .50, 1.10, .40, 0, 1.05, 1.0), corner=(C24, .16, .95, .5, .03, 1.25, 1.05))


@functools.lru_cache(None)
def crop(name, px=420):
    if name in NEW: return np.asarray(Image.open(f'/home/user/v2/out/v9/photos/scenes/{name}.png').convert('RGB').resize((px, px), Image.LANCZOS))
    f, cx, cy, d, warm, br, sat = PICS[name]; im = Image.open(A + f + '.png').convert('RGB'); W, H = im.size; d *= W
    x = min(max(cx * W - d / 2, 0), W - d); y = min(max(cy * W - d / 2, 0), H - d); im = im.crop((int(x), int(y), int(x + d), int(y + d))).resize((px, px), Image.LANCZOS)
    im = ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(br)).enhance(sat); a = np.asarray(im).astype(np.float32) * np.array([1 + warm, 1, 1 - warm]); return np.clip(a, 0, 255).astype(np.uint8)


@functools.lru_cache(None)
def pic(name):
    a = crop(name); return skia.Image.fromarray(np.ascontiguousarray(np.dstack([a, np.full(a.shape[:2], 255, np.uint8)])), skia.kRGBA_8888_ColorType)


if __name__ == '__main__':
    from PIL import ImageDraw
    ALL = list(PICS) + list(NEW); S = Image.new('RGB', (8 * 210, 4 * 235), '#222'); d = ImageDraw.Draw(S)
    for i, k in enumerate(ALL): x, y = i % 8 * 210, i // 8 * 235; S.paste(Image.fromarray(crop(k)).resize((200, 200), 1), (x, y)); d.text((x, y + 205), k, fill='white')
    S.save('/home/user/v2/out/v9/photos/pics.png')
