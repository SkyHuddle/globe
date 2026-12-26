"""2: mid-drag, over the page: the space waits under the sticker. The rest of the wall does not move."""
from y_stick_it_in_common import *
if __name__ == '__main__':
    A = wall20(); h = ('australia', 339, 664, 100, 8); s = page(20, bare=True); space_for(s, *slot(A)); wall(s.c, A, ('australia',)); s.changed(); card(s, 'Let go to stick it in', 'Or put it back here', button=None, stickers=(), hole=('australia', *ON_PAPER))
    def hand(c): held(c, *h, ((.35, -.20), -30), high=.6); touch(c, 309, 662)
    end7(s, '02-in-your-hand.png', dot=2, over=hand)
