"""The price screen, a proposal. Everything about what is extra, and the price itself, is a placeholder for the owner (see v8/price/notes.md).
Tone: the free part first and largest, then four extras shown by our own pictures, one button, one way out. Nothing that hurries anyone."""
import q_air                                                 # more air after a figure that ends in 1
from q_share_screens import *
import q_share_common as Q, q_widgets_common as WG
from q_widgets_common import number, newest
from u_kit import *
from PIL import Image
OUT_P = '/mnt/project-files/mockups/v9/price/'; os.makedirs(OUT_P, exist_ok=True)
V8_ = '/mnt/project-files/mockups/v9/'
PRICE, NAME = '$9.99', 'The full passport'                     # both placeholders
TILE = 0xFF1B3A68                                              # v9: the page is the Passport's navy, glow and all (sheet_ground); its tiles are the same navy, lit
def sheet_ground(s, top):
    """The Passport's own ground inside the sheet's outline, its glow a little higher, behind the cream card."""
    p = rrect(0, top, 402, 900, (RADIUS.sheet, RADIUS.sheet, 0, 0)); a = navy_pixels(1206, 2622, (201, 300, 330, 560)); im = skia.Image.fromarray(np.ascontiguousarray(np.dstack([a, np.full(a.shape[:2], 255, np.uint8)])), skia.kRGBA_8888_ColorType)
    s.c.save(); s.c.clipPath(p, True); s.c.drawImageRect(im, skia.Rect.MakeWH(402, 874), LINQ); s.c.drawPath(p, paint(NAVY_EDGE, .62)); s.c.drawPath(p, paint(shader=linear(0, top, 0, top + 40, [0x40FFFFFF, 0x00FFFFFF]), stroke=1.6)); s.c.restore(); s.changed()
PAPER = 0xFFF6F1E7; COBALT = COVER
LINQ = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)


def img(f, w, h, crop=None):
    """A picture file cut to w:h and brought to three pixels a point."""
    a = Image.open(f).convert('RGB') if isinstance(f, str) else f; W_, H_ = a.size
    if crop: a = a.crop(crop); W_, H_ = a.size
    k = min(W_ / w, H_ / h); cw, ch = k * w, k * h; a = a.crop((round((W_ - cw) / 2), round((H_ - ch) / 2), round((W_ + cw) / 2), round((H_ + ch) / 2))).resize((round(w * 4), round(h * 4)), Image.LANCZOS)
    q = np.dstack([np.asarray(a), np.full((a.height, a.width), 255, np.uint8)]); return skia.Image.fromarray(np.ascontiguousarray(q), skia.kRGBA_8888_ColorType).withDefaultMipmaps()


def drop_shadow(c, p, dy=5, blur=8, a=.42):
    c.save(); c.translate(0, dy); c.drawPath(p, paint(NAVY_SHADE, a, blur=blur)); c.restore(); c.save(); c.translate(0, 1); c.drawPath(p, paint(NAVY_SHADE, a * .7, blur=1.6)); c.restore()


# ---- the four small pictures, each centred on (0, 0) of its own canvas -----------------
def pic_widgets(s):
    c = s.c; z = 80 / 162                      # laid like the year pictures beside them: two, tilted, one on the other
    for f, x, y, t in ((newest, 34, 3, 6), (number, -34, -3, -5)): c.save(); c.translate(x, y); c.rotate(t); c.scale(z, z); c.translate(-81, -81); f(s, 0, 0); c.restore(); s.changed()


def pic_share(s):
    c = s.c; h = 106; w = h * 9 / 16
    for f, x, t in (('picture-2025.png', 25.5, 6), ('picture-2026.png', -26.5, -5)):
        c.save(); c.translate(x, 0); c.rotate(t); p = rrect(-w / 2, -h / 2, w, h, 7); drop_shadow(c, p); c.save(); c.clipPath(p, True); c.drawImageRect(img(V8_ + 'share/' + f, w, h), skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), LINQ); c.restore(); c.restore()
    s.changed()


BACK = '/home/user/v2/out/v9/price/back_portugal_v9.png'                # v9: the back as sticker-photo/04 draws it now
def photo_back(s, cx, cy, w, tilt):
    """The turned-over sticker exactly as sticker-photo/04 draws it (its Back class, called once and kept as a picture here)."""
    if not os.path.exists(BACK): from q_sticker_photo_common import Back; Back('portugal', 338, photo='tram').img.save(BACK)
    c = s.c; im = skia.Image.open(BACK).withDefaultMipmaps(); h = w * im.height() / im.width(); r = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h); c.save(); c.translate(cx, cy); c.rotate(tilt)
    for dy, b, a in ((5, 6, .45), (1.4, 1.2, .4)): c.save(); c.translate(0, dy); c.drawImageRect(im, r, LINQ, skia.Paint(AntiAlias=True, ImageFilter=skia.ImageFilters.Blur(b, b), ColorFilter=skia.ColorFilters.Blend(T.rgba(NAVY_SHADE, a), skia.BlendMode.kSrcIn))); c.restore()
    c.drawImageRect(im, r, LINQ); c.restore(); s.changed()


def pic_photo(s):
    photo_back(s, 27.7, -4, 92, 6)
    Q.stick(s.c, 'portugal', -34.3, 8, 78, -7, 3, shade=NAVY_SHADE); s.changed()


def mini_cover(c, x, y, w, col, t):
    """The passport's cover without its words: board, spine, foil line, globe, pages at the edge."""
    from p4_00_cover import globe4
    h = w * 584 / 374; c.save(); c.translate(x, y); c.rotate(t); r = (2, w * .09, w * .09, 2); p = rrect(-w / 2, -h / 2, w, h, r, smooth=0)
    q = rrect(-w / 2 + 1, -h / 2 + 2.4, w + 1.4, h + .4, r, smooth=0); drop_shadow(c, q); c.drawPath(q, paint(0xFFEFE9DA)); c.drawPath(p, paint(col))
    c.save(); c.clipPath(p, True); c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w * .09, h), paint(0xFF000000, .16)); c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), paint(shader=linear(-w / 2, -h / 2, w / 2, h / 2, [0x30FFFFFF, 0x00FFFFFF, 0x26000000], [0, .5, 1])))
    class _C: pass
    k = _C(); k.c = c; cloth(k, p, .22); c.restore(); c.drawPath(p, paint(shader=linear(-w / 2, -h / 2, w / 2, h / 2, [0x70FFFFFF, 0x14FFFFFF, 0x00FFFFFF], [0, .4, 1]), stroke=.8))
    foil = linear(-w * .42, -h * .46, w * .42, h * .34, [0xFFFFF8E2, 0xFFF6D893, 0xFFE2B65C], [0, .5, 1]);      # one light from the upper left, as on passport/01
    i = w * .055; c.drawPath(rrect(-w / 2 + w * .09 + i, -h / 2 + i, w * .91 - 2 * i, h - 2 * i, 3), paint(shader=foil, stroke=.8))
    cx = w * .045; g = w * .27; c.drawCircle(cx, 0, g + 2.2, paint(shader=foil, stroke=1)); 
    class _S: pass
    q = _S(); q.c = c; globe4(q, cx, 0, g, col, max(.8, w * .012)); c.restore()


COVERS = (0xFF7C1F33, 0xFF155A41, COBALT)                      # wine, forest, and the cobalt everyone has
def pic_covers(s):
    for col, x, y, t in ((COVERS[0], -35.8, 4, -8), (COVERS[1], 34.2, 4, 8), (COVERS[2], -.8, -1, 0)): mini_cover(s.c, x, y, 62, col, t)
    s.changed()


EXTRAS = (('Widgets', 'Home · Lock Screen', pic_widgets), ('Year pictures', 'Any year, to share', pic_share), ('Sticker photos', 'One behind each', pic_photo), ('Cover colors', 'Wine or forest', pic_covers))
def tile(s, x, y, w, h, name, sub, pic):
    c = s.c; p = rrect(x, y, w, h, RADIUS.card); c.drawPath(p, paint(TILE)); s.changed(); room = w - 32
    c.save(); c.clipPath(p, True); c.translate(x + w / 2, y + (h - 50) / 2); pic(s); c.restore(); s.changed()
    c.drawPath(rrect(x + .5, y + .5, w - 1, h - 1, RADIUS.card - .5), paint(WHITE, .08, stroke=1)); s.changed()
    for t_, st, b in ((name, 'body', True), (sub, 'caption', False)):
        if wide(t_, st, b) > room: print('   TILE TOO LONG', t_, round(wide(t_, st, b) - room, 1))
    put(s, name, x + 16, y + h - 35, 'body', strong=True); put(s, sub, x + 16, y + h - 15, 'caption', TEXT_2)
