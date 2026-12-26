"""Photos 01, the offer, on the v8 tiles. The card is q_photos_1's own; the tiles under it are first launch 08's (88 high, no arrow), put there as
q_first_launch_8.py does it; first-launch/08-photos-later.png is a copy of this file. The heading of the next group looks out above the tab bar. python3 screens/q_photos_1b.py"""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
import q_first_launch_places as FP
import q_photos_1 as P
OUT = '/mnt/project-files/mockups/v9/photos/'
P.bars = lambda s, y, L: FP.bars(s, y, L) if y < 700 else y; P.heading = lambda s, y, *a: (FP.heading(s, y, *a), 900)[1]


def screen(): return P.screen()


if __name__ == '__main__':
    FP.OUT = OUT; FP.done.__globals__['OUT'] = OUT; FP.end(screen(), '01-offer.png', fade=(784, 791))
