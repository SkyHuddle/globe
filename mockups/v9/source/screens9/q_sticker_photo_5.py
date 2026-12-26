"""05 The turn, caught halfway: the front lifts at the right and comes over; the photo is on its other side."""
from q_sticker_photo_4 import *
def turned(k, photo, W=WID, px=.53, py=.5, ang=-17, r=24): b = Back(k, W, photo=photo); return b, Bent(b, front_tex(b), tex(b.img)[:, ::-1], room=70, px=b.w * px, py=b.h * py, ang=ang, r=r)
if __name__ == '__main__':
    s = stage('portugal'); b, q = turned('portugal', 'tram'); q.lay(s, 201 + 40, TOP_ + b.H / 2, deep=1.15); finish(s, '05-turning.png')
