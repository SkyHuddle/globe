"""One menu style: sticker-photo/06 and share/03 with the very menu of places-tab/09 (y_places_common.menu): icon left, medium text, inset lines, 48 a row, red last behind the wide gap."""
from p_store_lib import *
from q_sticker_photo_7 import *
import q_share_common as Q
from y_places_common import menu, RED
from q_passport_3 import countries as plain
def base(s): c = s.c; chrome(s, 2); s.changed(); c.drawRect(skia.Rect.MakeWH(402, 874), paint(0xFF0E0A28, .55)); s.changed()
def end(s, f): s.changed(); status_bar(s); home_indicator(s); s.save(OUT9 + f)
MW = 220
def photo():
    s = countries(hold=('portugal',)); base(s); k = 'portugal'; t = next(i[4] for i in load('wall') if i[0] == k); cx, cy, z = 246, 272, 168; b, q = peek(k); f = z / b.W; q.lay(s, cx, cy, t * .5, f, deep=1.); s.changed()
    menu(s, min(386 - MW, cx - MW / 2), 372, MW, (('Share sticker', 'export', False, WHITE), ('Turn over', 'flip-horizontal', False, WHITE), ('Change photo', 'image', False, WHITE), None, ('Remove photo', 'trash', False, RED))); end(s, 'after-menu-photo.png')
def share():
    s = plain(); base(s); k = 'iceland'; _, x, y, w, t = slot(load('wall'), k); cx = round(x); Q.stick(s.c, k, cx, 262, 168, t * .5, 3, shade=0xFF05031A, lift=2.6, deep=1.2); s.changed()
    menu(s, max(16, min(386 - MW, cx - MW / 2)), 372, MW, (('Share sticker', 'export', False, WHITE), ('Turn over', 'flip-horizontal', False, WHITE), ('Add photo', 'image', False, WHITE))); end(s, 'after-menu-share.png')
photo(); share()
ba_sheet(NOW + 'sticker-photo/06-menu.png', OUT9 + 'after-menu-photo.png', 'ba-menu.png'); ba_sheet(NOW + 'share/03-share-sticker.png', OUT9 + 'after-menu-share.png', 'ba-menu-2.png')
