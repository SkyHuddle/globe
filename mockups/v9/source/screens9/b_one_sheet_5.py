"""One sheet 5: the small passport tapped, half-way. The booklet leaves its place, the sheet sinks, the globe goes dark."""
from b_one_sheet_common import *
import c_navigation_common as C
s = globe_screen(counts=None); c = s.c; from b_common import _counts
_counts(s, (19, 23, 164)); wheel_button(s)
f = s.snapshot()[..., :3].astype(np.float32) * .42 + np.array([3, 3, 5]); s.blit(np.clip(f, 0, 255).astype(np.uint8), 0, 0); s.changed()
top = 788; nav.dark_glass(s, 8, top, 386, 104, rt=36, rb=54, blur=22, tint=.52, shadow=.40); c.drawPath(capsule(201 - 29, top + 5, 58, 4), paint(T.WHITE, .38)); s.changed()
text(s, 'Places', 28, top + 55, size=28, width='semiexpanded', weight='bold', tracking_em=-.012)
c.drawPath(rrect(270, top + 27, 36, 50, 5), paint(T.BLACK, .34)); c.drawPath(rrect(270.5, top + 27.5, 35, 49, 4.5), paint(T.WHITE, .22, stroke=1)); s.changed(); plus_button(s, 350, top + 52)
W = 341 * .70; H = 485 * .70; x, y = 232 - W / 2, 578 - H / 2
C.passport(s, x, y, W, tilt=6, shadow=.8)
save(s, OUT + '05-passport-rising.png')
