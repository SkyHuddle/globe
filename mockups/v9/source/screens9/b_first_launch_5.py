"""First launch 5, the finish: the home screen everyone else will know, with one pin and a passport already full.  python3 b_first_launch_5.py"""
from b_first_launch_common import *
import b_common as B

TW, TH, TX, TY = 370, 84, 16, 662                         # the toast


def main():
    f = SCRATCH + 'home.npy'
    if os.path.exists(f): s = Screen(); blit(s, np.load(f)); g = Globe(1206, 2622, **B.CAMERA)
    else: s = B.globe_screen(counts=None, markers=None); g = s.globe; np.save(f, s.snapshot()[..., :3])
    x, y, *_ = g.project(41.88, -87.63); marker(s, x / 3, y / 3, 26); s.changed()
    counts_row(s, (('19', 'countries'), ('23', 'states'), ('1', 'city')))
    B.sheet(s, 'rest', subtitle='Add your cities next')
    cx, cy = 288, B.STOPS['rest'] + 52                      # the ring round the passport button
    for q, a in ((0, 1), (6.5, .42)): s.c.drawPath(rrect(cx - 23 - q, cy - 30 - q, 47 + 2 * q, 61 + 2 * q, 10 + q), paint(T.WHITE, a, stroke=2.4 if not q else 2))
    s.changed(); dark_glass(s, TX, TY, TW, TH, rt=28, tint=.72, blur=20)
    for k, dx, t in (('italy', 0, -9), ('japan', 42, 7)): sticker(s, k, TX + 36 + dx, TY + TH / 2 + (2 if dx else -2), 46, t)
    x = TX + 113; text(s, 'Your passport is ready.', x, TY + 35, size=18, **BIG)
    text(s, 'We stuck 19 stickers in for you.', x, TY + 58, size=16, width='normal', weight='medium', color=0xFFE4E6EA); s.changed()
    finish(s, '05-ready.png')


if __name__ == '__main__': main()
