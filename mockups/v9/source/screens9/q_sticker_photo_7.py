"""07 The wall: a sticker that holds a photo has one corner folded over, with a sliver of that photo on it. The other stickers lie flat."""
from q_sticker_photo_4 import *
import q_passport_common as Q8, c_passport_common as K, q_stickers_page as SP
HOLD = dict(portugal=('tram', .60, .66), peru=('mountain', .72, .89), france=('cafe', .50, .85), germany=('dusk', .20, .44), greece=('dusk', .12, .09))      # the picture, and which part of it shows on the fold: a strong colour, or the fold reads as plain white vinyl
FOLD, WIDER = (50, 62), dict(peru=88)      # always the lower right corner, always about this wide (of a sticker 338 wide); a rounder corner needs more. No letter is covered.
@lru_cache(None)
def peek(k, ANG=None, CHORD=None):
    """The front with its corner over. The sliver is the photo itself, not the paper strip that would really be there: this is a sign, and it has to say "photo"."""
    ANG, CHORD = ANG or FOLD[0], CHORD or WIDER.get(k, FOLD[1]); ph, u, v = HOLD[k]; b = Back(k, WID, photo=ph, words=False, strip=-12, fit=(ph, u, v, 1.6), rim=4.6); b0 = b.photo_rect; x0, y0, x1, y1 = b.box
    F = front_tex(b); ys, xs = np.where(F[..., 3] > .5); a = math.radians(ANG); p, q = (xs * math.cos(a) + ys * math.sin(a)) / TEX, (-xs * math.sin(a) + ys * math.cos(a)) / TEX; m = p.max(); d = next(d for d in np.arange(8, 70, .5) if np.ptp(q[np.abs(p - (m - d)) < .3]) > CHORD); i = int(p.argmax())
    cx, cy = b.w - xs[i] / TEX + d * .6, ys[i] / TEX - d * .6      # the fold, in the back's own layout: bring the chosen part of the picture there
    def rect(): im, r = b0(); return im, skia.Rect.MakeXYWH(cx - u * r.width(), cy - v * r.height(), r.width(), r.height())
    b.photo_rect = rect; b.img = b.make(False, None); return b, Bent(b, F, tex(b.img)[:, ::-1], room=12, px=xs[i] / TEX - d * math.cos(a), py=ys[i] / TEX - d * math.sin(a), ang=ANG, r=3.6, flat=.95, cast=(-2, 1.5, 3, .5))
def square(k, im, w, h, W, H):
    """A picture of the sticker put where the wall's own cached square has it, so nothing on the wall moves."""
    o = K.body(k); a = o.toarray()[..., 3] > 128; ys, xs = np.where(a); n = o.width(); z = 1000 / n; x0, x1, y0, y1 = xs.min() * z, (xs.max() + 1) * z, ys.min() * z, (ys.max() + 1) * z; S = skia.Surface.MakeRaster(skia.ImageInfo.Make(1000, 1000, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType)); q = S.getCanvas(); q.clear(0); f = (x1 - x0) / W
    q.drawImageRect(im, skia.Rect.MakeXYWH((x0 + x1) / 2 - w * f / 2, (y0 + y1) / 2 - h * f / 2, w * f, h * f), SMP); return S.makeImageSnapshot().withDefaultMipmaps()
def countries(hold=HOLD, skip=()):
    """Every sticker in `hold` gets its corner."""
    old = K.body; new = {}; Q8.HOLDS.clear()
    for k in hold: b, q = peek(k); new[k] = square(k, q.img, q.w, q.h, b.W, b.H)
    K.body = lambda k: new.get(k) or old(k)
    try: s = page8(2); SP.countries(s, 19, skip=skip); return s
    finally: K.body = old
if __name__ == '__main__': s = countries(); chrome(s, 2); finish(s, '07-wall-hint.png')
