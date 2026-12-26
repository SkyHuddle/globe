"""06 Holding a sticker that has a photo: share/03's recipe (risen straight up from its own place; same size, light, menu and the same 12 between sticker and menu): it has a photo, so Change and Remove stand where Add photo was."""
from q_sticker_photo_7 import *
s = countries(hold=('portugal',), skip=('portugal',)); c = s.c; chrome(s, 2); s.changed(); c.drawRect(skia.Rect.MakeWH(402, 874), paint(*NAVY_VEIL)); s.changed()
k = 'portugal'; _, px, py, _, t = SP.slot(k); cx, cy, z = round(px), 276, 160; b, q = peek(k); f = z / b.W; q.lay(s, cx, cy, t * .5, f, deep=1.); s.changed()
menu(s, min(386 - 220, cx - 110), 372, 220, (('Share sticker', 'export', False, WHITE), ('Turn over', 'flip-horizontal', False, WHITE), ('Change photo', 'image', False, WHITE), None, ('Remove photo', 'trash', False, RED)))
finish(s, '06-menu.png')
