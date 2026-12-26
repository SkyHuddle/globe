"""Map tab 1c: a numbered marker is tapped. A small label says what the number counts, and the count it belongs to lights at the top. Built on the finished
home picture: nothing is rendered again and nothing else moves. A tap on the label, or a second tap on the marker, zooms in (01b)."""
import q_air                                                 # more air after a figure that ends in 1
import q_globe
from u_kit import *
import u_kit as U
from PIL import Image
D = '/mnt/project-files/mockups/v9/map-tab/'
if __name__ == '__main__':
    a = np.asarray(Image.open(D + '01-home.png').convert('RGBA')).copy()
    m = a[1060:1190, 180:275, :3].min(-1) > 250; ys, _ = np.nonzero(m); r = m[ys.min() + 22]; xs = np.nonzero(r)[0]; top, mx = (ys.min() + 1060) / 3, (xs.min() + xs.max() + 361) / 6; print('head top', top, 'centre', mx, 'width', np.ptp(xs) / 3)      # the marker over the western states, measured
    s = Screen(); s.blit(a, 0, 0); s.changed(); c = s.c
    c.drawPath(capsule(317 - 54, 58, 108, 68), paint(WHITE, .20)); s.changed(); put(s, 164, 317, 98, 'display', WHITE, 'center'); put(s, 'cities', 317, 118, 'caption', WHITE, 'center')
    A, B = '26 cities', '· Tap to zoom in'; wa, wb = wide(A, 'caption', True), wide(B, 'caption'); w = 18 + wa + 4 + wb + 18; h = 44; x, y = MARGIN, top - 3 - 9 - h
    glass(s, x, y, w, h, 22, sdf=U._tailed(mx - x, y)); put(s, A, x + 18, y + 27.4, 'caption', WHITE, strong=True); put(s, B, x + 18 + wa + 4, y + 27.4, 'caption', T.rgba(WHITE, .86)); print('label', x, y, w, h)
    x, y, n = min(q_globe.groups(q_globe.Globe(1206, 2622, **q_globe.CAMERA)), key=lambda m: abs(m[0] - mx)); assert n == 26; q_globe.drop(s, x, y, n)      # the marker it belongs to stays white: the label's shadow falls behind it
    print(s.save(D + '01c-tap-a-number.png'))
