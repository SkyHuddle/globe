"""02 The phone's own photo picker, drawn as a plain sheet: a title, Cancel, a grid. One tap picks."""
from q_sticker_photo_4 import *
import q_photos_pics as QP_
QP_.PICS.update({k: ('../../' + TRAM[len('/home/user/v2/'):], *v[1:]) for k, v in QP_.PICS.items() if v[0] == 'lisbon-street-2019'}); pic = QP_.pic      # the street the picker shows is the street that lies behind the sticker
GRID = 'table lake lights street cup window terraces coffee dusk roofs tiles lamp castle peak wall corner pine paper'.split()
s = stage('portugal'); b = Back('portugal', WID, invite=invite); rest(b).lay(s, middle(b), TOP_ + b.H / 2); c = s.c; c.drawRect(skia.Rect.MakeWH(402, 874), paint(NAVY_VEIL[0], .35)); s.changed()
X, Y, W, H = 8, 150, 386, 700; p = rrect(X, Y, W, H, (RADIUS.sheet, RADIUS.sheet, RADIUS.sheet_bottom, RADIUS.sheet_bottom)); shadow(s, p, dy=-6, blur=20, alpha=.5, color=NAVY_SHADE); c.drawPath(p, paint(0xFF0F1A30)); c.drawPath(capsule(201 - 18, Y + 7, 36, 5), paint(WHITE, .3)); s.changed()
say(s, 'Choose a photo', 201, Y + 46, 'row', WHITE, 'center'); say(s, 'Cancel', 32, Y + 46, 'body', WHITE)
g = 3; w = (W - 2 * g) / 3; y0 = Y + 72; c.save(); c.clipPath(p, True)
for i in range(18):
    x, y = X + i % 3 * (w + g), y0 + i // 3 * (w + g)
    if y > Y + H: break
    c.drawImageRect(pic(GRID[i]), skia.Rect.MakeXYWH(x, y, w, w), SMP)
c.restore(); s.changed(); finish(s, '02-pick.png')
