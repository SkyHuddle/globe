"""App Store pictures: 430 x 932 pt at 3x = 1290 x 2796 px. One flat continent colour, one near-black headline, our own plain phone shape, large stickers.
Stickers: this round's own cache (900 px across, drawn again by q_store_stickers.py), never a blown-up crop of a screen."""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
import os
from functools import lru_cache
from PIL import Image
import numpy as np, skia
import c_passport_common as K0, b_stick_it_in_common as B0
_old = B0.body; BIG = '/home/user/v2/out/v9/app-store/st_%s.png'
@lru_cache(None)
def _body(k):
    f = BIG % k
    if k in ('japan', 'united_states'): return skia.Image.open('/home/user/v2/out/v9/app-store/flat_%s.png' % k).withDefaultMipmaps()      # flat: a folded corner means "has a photo"
    if not os.path.exists(f): print('   small cache for', k); return _old(k)
    a = np.asarray(Image.open(f).convert('RGBA')).copy(); al = a[..., 3].astype(np.float32); a[..., 3] = (np.clip((al - 190) / 55, 0, 1) * 255).astype(np.uint8)
    return skia.Image.fromarray(np.ascontiguousarray(a), colorType=skia.kRGBA_8888_ColorType).withDefaultMipmaps()
K0.body = B0.body = _body
from c_passport_common import stick, tinted, BOX, LIN
from b_stick_it_in_common import held
from u_kit import *
from kit.text import text_path
V8 = '/mnt/project-files/mockups/v9/'                         # the finished screens (the name is older than the set)
OUT = V8 + 'app-store/'; SCR = '/home/user/v2/out/v9/app-store/'; W, H = 430, 932
SEAM = ('mexico', 438, 828, 156, -9)                          # the sticker lying across pictures 1 and 2: x counted in picture 1
PH = (59, 208, 312)                                          # the phone's screen: x, y, width. Height follows: 312 / 402 * 874 = 678
BEZ = 9.5


def page(colour, lines, size=51, y=92):
    s = Screen(W, H, 3, bg=colour)
    for i, t in enumerate(lines):
        st = dict(size=size, width='semiexpanded', weight='bold', tracking_em=-.035); b = text_path(t, 0, 0, **st).computeTightBounds(); d = text_path('.', 0, 0, **st).computeTightBounds().width() if t[-1] == '.' else 0
        print('   headline', t, round(b.width()), 'of', W - 56); x = W / 2 - (b.left() + b.right() - d / 2) / 2      # centred by what the eye sees; the full stop hangs by half its width
        text(s, t, x + b.left(), y + i * size * 1.03, color=INK, size=size, width='semiexpanded', weight='bold', tracking_em=-.035)
    s.changed(); return s


def dark(colour, k=.42): return T.mix(colour, 0xFF14110A, k)


def phone(s, pic, at=PH, tint=0xFF14110A, shadow_=.30):
    """A plain dark slab of our own, no buttons, no maker's details. pic: path or skia image of a 402 x 874 screen."""
    x, y, w = at; h = w * 874 / 402; z = w / 402; r = 52 * z; c = s.c; im = skia.Image.open(pic) if isinstance(pic, str) else pic
    o = rrect(x - BEZ, y - BEZ, w + 2 * BEZ, h + 2 * BEZ, r + BEZ)
    shadow(s, o, dy=16, blur=20, alpha=shadow_, color=tint); shadow(s, o, dy=3, blur=4, alpha=shadow_ * .8, color=tint)
    c.drawPath(o, paint(0xFF08090A)); c.drawPath(rrect(x - BEZ + .9, y - BEZ + .9, w + 2 * BEZ - 1.8, h + 2 * BEZ - 1.8, r + BEZ - .9), paint(0xFF4A4C52, stroke=1.1))
    c.save(); c.clipPath(rrect(x, y, w, h, r), True); c.drawImageRect(im, skia.Rect.MakeXYWH(x, y, w, h), skia.SamplingOptions(skia.CubicResampler.Mitchell())); c.restore(); s.changed()
    return lambda u, v: (x + u * z, y + v * z), z


def seam(s, n):
    k, x, y, w, t = SEAM; stick(s.c, k, x - (n - 1) * W, y, w, t); s.changed()


def done(s, name): os.makedirs(OUT, exist_ok=True); print(s.save(OUT + name))
