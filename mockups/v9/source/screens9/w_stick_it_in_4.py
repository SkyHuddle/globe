"""4: moving a sticker later. Peru is up, its place waits, everything else stays."""
from w_stick_it_in_common import *
from w_stick_it_in_3 import landed
if __name__ == '__main__':
    A = landed(load('wall')); h = ('peru', 319, 317, 94, 6); report(A, extra=[('hand', *h)], skip=('peru',)); s = page(20, finish=True); space_for(s, *slot(A, 'peru'), q='SA'); wall(s.c, A, ('peru',))
    say(s, 'Put it anywhere you like', 201, 754.3, 'caption', TEXT_2, 'center')
    def hand(c): held(c, *h, ((.34, -.24), -36), high=.55); touch(c, 338, 317)
    end7(s, '04-move-it-later.png', over=hand)
