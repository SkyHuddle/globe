"""1 Opening: the button pressed, the sheet dropping away, the wheel coming up from behind it. Still today."""
from b_year_wheel_common import *
import b_common as B
from kit.icons import icon
LIFT, DROP = 62, 26                       # pt the wheel still has to rise; pt the sheet has already fallen


def main():
    s = B.globe_screen(); k = LIFT / 200
    s.blit(sink(s.snapshot()[..., :3], 640, 860, .30), 0, 0)
    wheel(s, 12, slots(), cy=CY + LIFT, pointer=False)
    # the sheet, on its way out: one-sheet's own header, a little lower and thinner in the hand
    top = B.STOPS['rest'] + DROP; nav.dark_glass(s, 8, top, 386, 150, rt=36, rb=54, blur=22, tint=.52, shadow=.40)
    s.c.drawPath(capsule(201 - 29, top + 5, 58, 4), paint(T.WHITE, .30)); s.changed(); empty = s.snapshot().astype(np.float32).copy()
    text(s, 'Places', 28, top + 55, size=28, width='semiexpanded', weight='bold', tracking_em=-.012); B.passport_button(s, 288, top + 52, 50); B.plus_button(s, 350, top + 52, 50)
    a = s.snapshot(); a[...] = (a * .6 + empty * .4 + .5).astype(np.uint8); s.changed()          # what was on it is already fading
    x, y = B.WHEEL                          # pressed: lit, and a touch smaller than at rest
    s.c.drawCircle(x, y, 27, paint(T.WHITE, .26)); s.c.drawCircle(x, y, 20.5, paint(T.WHITE)); s.changed(); icon(s, 'clock-counter-clockwise', x, y, 22.5, INK, weight='bold')
    s.changed(); save(s, '01-opening.png')
main()
