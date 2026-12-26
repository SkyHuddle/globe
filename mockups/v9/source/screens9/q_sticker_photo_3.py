"""03 Place it: the photo lies under the sticker's outline, dimmed where it will be cut away. Same place and size as 04, so Done changes nothing but the light."""
from q_sticker_photo_4 import *
s = Screen(bg=GROUND8); navy_ground(s); c = s.c; b = Back('portugal', WID, photo='tram'); X0, Y0 = middle(b) - b.w / 2, TOP_ + b.H / 2 - b.h / 2; im, r = b.photo_rect()
c.saveLayer(None, None); c.save(); c.translate(X0, Y0); c.drawImageRect(im, r, SMP); c.restore(); c.drawRect(skia.Rect.MakeWH(402, 874), skia.Paint(Color=T.rgba(NAVY_VEIL[0], .60), BlendMode=skia.BlendMode.kSrcATop)); f1 = r.bottom() + Y0; print('photo', r.left() + X0, r.top() + Y0, r.right() + X0, f1)
for y0, y1 in ((132, 34), (f1 - 96, f1)): c.drawRect(skia.Rect.MakeWH(402, 874), skia.Paint(BlendMode=skia.BlendMode.kDstIn, Shader=linear(0, y0, 0, y1, [0xFF000000, 0x80000000, 0x00000000], [0, .5, 1])))
c.restore(); c.save(); c.translate(X0, Y0)      # what will be cut away: under the page's veil, its top and foot melting into the navy ground
full = skia.Rect.MakeWH(b.w, b.h); c.saveLayer(); c.drawImageRect(im, r, SMP); c.saveLayer(None, skia.Paint(BlendMode=skia.BlendMode.kDstIn)); c.drawImageRect(alpha_image(b.A), full, SMP); c.restore(); c.restore()
c.save(); c.clipPath(b.low(), True); c.drawImageRect(b.img, full, SMP, skia.Paint(AntiAlias=True, Alphaf=.80)); c.restore()      # the strip, as it will lie over the photo
cut = b.edge_path(.8); c.drawPath(cut, paint(NIGHT_, .5, stroke=5, blur=2.5)); c.drawPath(cut, paint(WHITE, stroke=2.4)); c.drawPath(b.path(b.slit()), paint(WHITE, .0)); c.restore(); s.changed()
say(s, 'Move and pinch to fit', 201, TOP_ + b.H + 41, 'body', WHITE, 'center')
w = (CONTENT_W - 8) / 2; navy_button(s, 'Cancel', MARGIN, 797, w); primary_button(s, 'Done', MARGIN + w + 8, 797, w); finish(s, '03-place-it.png')
